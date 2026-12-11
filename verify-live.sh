#!/usr/bin/env bash
# Pages가 켜진 뒤 라이브 상태를 확인합니다.  bash verify-live.sh
set -uo pipefail
REPO="sgersg-cmd/sunmulcheck"
URL="https://sgersg-cmd.github.io/sunmulcheck/"

echo "== 저장소 Pages 설정"
gh api "repos/$REPO/pages" --jq '{status,build_type,source,html_url}' 2>&1 | head -5

echo "== HTTP 확인 (최대 3분)"
for i in $(seq 1 18); do
  code=$(curl -s -o /dev/null -w "%{http_code}" "$URL")
  echo "   $i) HTTP $code"
  [ "$code" = "200" ] && { echo "OK  $URL"; break; }
  sleep 10
done

echo "== 핵심 요소 확인 (index.html)"
body=$(curl -sL "$URL")
# 상품 카드 문구는 products.json 에서 클라이언트가 렌더하므로 HTML 에는 없습니다.
for k in "선물체크" "수수료를 제공받습니다" "assets/logo.png" "products.json"; do
  printf '   %-24s %s\n' "$k" "$(printf '%s' "$body" | grep -c "$k")"
done
echo "   index.html bytes: $(printf '%s' "$body" | wc -c)"

echo "== 데이터 확인 (products.json)"
json=$(curl -sL "${URL}products.json")
printf '   %-24s %s\n' "상품 수" "$(printf '%s' "$json" | grep -o '"title"' | wc -l)"
printf '   %-24s %s\n' "부이 폴딩 카메라" "$(printf '%s' "$json" | grep -c "부이 폴딩 카메라")"
printf '   %-24s %s\n' "gift-link 링크" "$(printf '%s' "$json" | grep -o 'gift-link\.kakao\.com' | wc -l)"
