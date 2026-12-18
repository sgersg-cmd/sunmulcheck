# 선물체크 · @sunmulcheck

상황별 센스 있는 선물 추천 링크 모음 페이지입니다.
👉 https://sgersg-cmd.github.io/sunmulcheck/

- `index.html` — 모바일 우선 Link-in-Bio 페이지 (검색·카테고리 필터·상품 카드)
- `products.json` — 화면에 그려지는 상품 데이터 (페이지는 이 파일만 읽습니다)
- `stats.html` — 관리용 클릭 통계 페이지 (검색엔진 noindex, 메인 페이지에서 링크 안 함)
- `assets/logo.png` — 로고, `assets/p/*.webp` — 상품 사진(900px)
- `build_products.py` — `../gift-shorts/products-batch1.json`을 `products.json`으로 변환
- `regen_images.py` — `products.json`의 상품 사진만 900px로 다시 내려받기 (데이터는 그대로)

## 화면 규칙 (2026-12-12 개편)

- 카드에는 **가격을 표시하지 않습니다.** 판매처 링크로 넘어가서 확인합니다.
- 카드 텍스트는 **번호 배지 + 제품명**만. 한 줄 부가설명은 넣지 않습니다.
- 사진은 2열 정사각 그리드, 최신 영상 상품(번호 14)은 전체 폭 히어로 카드.
- 상단·하단 대가성 고지(카카오 큐레이터·쿠팡 파트너스)는 항상 유지합니다.

## 새 영상·새 상품 추가하기

1. `projects/gift-shorts/`에 새 배치 JSON(예: `products-batch2.json`)을 만들고, `build_products.py`의 `SRC` 목록에 경로를 추가합니다.
2. `META`에 상품 코드(`code`)별 짧은 제목·카테고리·한 줄 설명을 적습니다. 없으면 상품명 앞부분이 쓰입니다. (한 줄 설명은 화면에 나오지 않고 검색에만 쓰입니다.)
3. 실행하면 `products.json`과 상품 사진이 갱신됩니다.

```bash
python3 build_products.py   # products.json + assets/p/*.webp 생성
git add -A && git commit -m "add: 새 상품" && git push
```

⚠️ **`build_products.py`를 돌리면 `products.json`이 `products-batch1.json` 기준으로 다시 만들어집니다.**
쿠팡 파트너스 상품(14번 알로코리아 알밤 손난로)은 배치 JSON에 없고 products.json에 직접 넣은 항목이라, 실행하면 사라집니다.
돌린 뒤에는 14번 항목을 다시 넣거나, `products.json`을 직접 수정하세요. 사진만 바꿀 때는 `python3 regen_images.py`를 쓰면 데이터가 건드려지지 않습니다.

맨 위 고정 상품은 `build_products.py`의 `PIN_FIRST`로 바꿀 수 있습니다. (현재 `products.json`에는 영상 순서대로 14번이 맨 위에 있습니다.)

## 클릭 추적 (2026-12-18 도입, 무료·가입 없음)

- **어디에 세는가**: 무료 카운터 `https://abacus.jasoncameron.dev` (계정·가입 없음, CORS 허용, IP당 10초에 30요청 한도). 카운터 namespace는 `sunmulcheck.sgersg-cmd.github.io`. (2026-12-18 22시 교차 검수에서, 이전 namespace `sgersg-cmd.github.io`에 남아 있던 배포 검증용 테스트 1건과 분리하려고 새 namespace로 시작했습니다. 이전 namespace는 더 이상 쓰지 않습니다.)
- **카드 클릭**: `i-<상품번호>`(상품별)와 `c-<채널>`(채널별)을 1씩 올립니다. 같은 카드를 0.8초 안에 두 번 누른 것은 1회로 셉니다.
- **페이지 열림**: `v-<채널>`.
- **채널 판별**: 주소의 `?ch=` → 같은 세션에 저장된 값 → `document.referrer` 도메인(youtube·instagram·facebook·threads·tiktok·naver) → `etc`(기타) 순.
- **채널별 링크(권장)**: 각 채널 프로필·설명의 링크를 아래처럼 바꾸면 채널 구분이 가장 정확합니다.

| 채널 | 링크 |
|---|---|
| 유튜브 (설명·채널 링크) | `https://sgersg-cmd.github.io/sunmulcheck/?ch=yt` |
| 인스타그램 (프로필) | `https://sgersg-cmd.github.io/sunmulcheck/?ch=ig` |
| 페이스북 (페이지) | `https://sgersg-cmd.github.io/sunmulcheck/?ch=fb` |
| 쓰레드 (프로필) | `https://sgersg-cmd.github.io/sunmulcheck/?ch=th` |
| 틱톡 (소개글 글자) | `https://sgersg-cmd.github.io/sunmulcheck/?ch=tt` |
| 네이버 블로그 | `https://sgersg-cmd.github.io/sunmulcheck/?ch=nb` |

  `?ch=` 없이 기존 주소(`https://sgersg-cmd.github.io/sunmulcheck/`)로 들어와도 referrer로 추정하고, 그것도 없으면 `etc`로 셉니다.
- **쿠팡 subId**: 카드 클릭 시 쿠팡 단축링크에 `?subId=sc-<채널>-<번호>` (예: `sc-yt-14`)가 자동으로 붙습니다. 쿠팡 파트너스 리포트의 실적 상세(링크ID → 채널ID)에서도 어느 채널·상품인지 보입니다. 카카오 링크(`gift-link.kakao.com`)는 건드리지 않습니다.
- **미리보기·검증용**: 주소 끝에 `?track=off`를 붙여 열면 카운터도 subId도 건드리지 않습니다.
- **통계 보기**: https://sgersg-cmd.github.io/sunmulcheck/stats.html — 채널별 열림·클릭·클릭률, 상품별 클릭 순위. 누적 합계만 보이며(기간별 추이 없음), Abacus 한도 때문에 첫 20개 요청 → 10.8초 대기 → 나머지 요청으로 약 11초 걸립니다. 요청이 실패(네트워크·타임아웃 8초·429·5xx)하면 다음 창에서 최대 2번 더 시도하고, 끝까지 실패한 항목은 0으로 세지 않고 `—`로 표시하며 상단에 경고를 띄웁니다.
- **직접 확인**: `curl https://abacus.jasoncameron.dev/get/sunmulcheck.sgersg-cmd.github.io/i-14` → `{"value":N}` (없는 키는 404 = 0). 6개월간 아무도 조회·적립하지 않으면 카운터가 만료되니, 통계 페이지를 가끔 열면 연장됩니다.
- **알려진 한계**: 봇 필터 없음, 기간별(일·주) 분리 없음, 같은 사람이 여러 번 누르면 그대로 누적. 쿠팡 파트너스의 클릭 수와는 집계 기준이 달라 절대값이 조금 다를 수 있습니다.

## 고지

이 페이지의 링크는 카카오 선물하기 큐레이터 활동의 일환으로, 주문 발생 시 일정액의 수수료를 제공받습니다.
이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.
