#!/usr/bin/env bash
# 저장소(sgersg-cmd/sunmulcheck)가 만들어진 뒤, 이 스크립트 한 번이면 배포까지 끝납니다.
#   bash deploy.sh
# 하는 일: 커밋 정리 → 원격 동기화(README가 있어도 안전) → push → GitHub Pages 활성화 → 라이브 확인
set -uo pipefail
cd "$(dirname "$0")"
REPO="sgersg-cmd/sunmulcheck"
URL="https://sgersg-cmd.github.io/sunmulcheck/"

echo "== 1. 원격 저장소 확인"
if ! gh repo view "$REPO" --json name -q .name >/dev/null 2>&1; then
  echo "!! 저장소 $REPO 가 아직 없습니다. https://github.com/new 에서 Public 으로 만들어 주세요."
  exit 2
fi

echo "== 2. 커밋"
git add -A
git diff --cached --quiet || git -c commit.gpgsign=false commit -m "chore: 페이지 갱신"
if ! git remote | grep -qx origin; then
  git remote add origin "https://github.com/${REPO}.git"
fi

echo "== 3. 원격 동기화"
git fetch origin main 2>/dev/null || true
if git rev-parse --verify origin/main >/dev/null 2>&1; then
  if git merge-base HEAD origin/main >/dev/null 2>&1; then
    git -c core.editor=true pull --rebase origin main || { echo "!! rebase 실패 — 수동 확인 필요"; exit 3; }
  else
    # 저장소 생성 시 README를 체크해 이력이 겹치지 않는 경우 (내용은 이 페이지 우선)
    git -c core.editor=true merge --allow-unrelated-histories -X ours --no-edit origin/main \
      || { echo "!! merge 실패 — 수동 확인 필요"; exit 3; }
  fi
fi

echo "== 4. push"
GIT_TERMINAL_PROMPT=0 git push -u origin main || { echo "!! push 실패 (권한/브랜치 확인)"; exit 4; }

echo "== 5. GitHub Pages 활성화"
if ! gh api "repos/$REPO/pages" >/dev/null 2>&1; then
  if out=$(gh api "repos/$REPO/pages" -X POST \
      -f build_type=legacy -f "source[branch]=main" -f "source[path]=/" 2>&1); then
    echo "   Pages 생성 요청 완료"
  else
    echo "   !! API로 Pages 활성화 불가: $(printf '%s' "$out" | head -1)"
    echo "      → https://github.com/$REPO/settings/pages 에서"
    echo "        Source: Deploy from a branch → main / (root) → Save"
  fi
fi

echo "== 6. 라이브 확인 (최대 3분)"
for i in $(seq 1 18); do
  code=$(curl -s -o /dev/null -w "%{http_code}" "$URL")
  echo "   $i) HTTP $code"
  [ "$code" = "200" ] && { echo "OK  $URL"; exit 0; }
  sleep 10
done
echo "!! 아직 200이 아닙니다. Pages 빌드 상태:"
gh api "repos/$REPO/pages" 2>&1 | head -30
exit 5
