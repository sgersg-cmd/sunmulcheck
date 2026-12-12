# 선물체크 · @sunmulcheck

상황별 센스 있는 선물 추천 링크 모음 페이지입니다.
👉 https://sgersg-cmd.github.io/sunmulcheck/

- `index.html` — 모바일 우선 Link-in-Bio 페이지 (검색·카테고리 필터·상품 카드)
- `products.json` — 화면에 그려지는 상품 데이터 (페이지는 이 파일만 읽습니다)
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

## 고지

이 페이지의 링크는 카카오 선물하기 큐레이터 활동의 일환으로, 주문 발생 시 일정액의 수수료를 제공받습니다.
이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.
