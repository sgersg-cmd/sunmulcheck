# 선물체크 · @sunmulcheck

상황별 센스 있는 선물 추천 링크 모음 페이지입니다.
👉 https://sgersg-cmd.github.io/sunmulcheck/

- `index.html` — 모바일 우선 Link-in-Bio 페이지 (검색·카테고리 필터·상품 카드)
- `products.json` — 화면에 그려지는 상품 데이터 (페이지는 이 파일만 읽습니다)
- `assets/logo.png` — 로고, `assets/p/*.webp` — 상품 썸네일
- `build_products.py` — `../gift-shorts/products-batch1.json`을 `products.json`으로 변환

## 새 영상·새 상품 추가하기

1. `projects/gift-shorts/`에 새 배치 JSON(예: `products-batch2.json`)을 만들고, `build_products.py`의 `SRC` 목록에 경로를 추가합니다.
2. `META`에 상품 코드(`code`)별 짧은 제목·카테고리·한 줄 설명을 적습니다. 없으면 상품명 앞부분이 쓰입니다.
3. 실행하면 `products.json`과 썸네일이 갱신됩니다.

```bash
python3 build_products.py   # products.json + assets/p/*.webp 생성
git add -A && git commit -m "add: 새 상품" && git push
```

맨 위 고정 상품은 `build_products.py`의 `PIN_FIRST`(현재 `k81c2Rmg` 부이 폴딩 카메라)로 바꿀 수 있습니다.

## 고지

이 페이지의 링크는 카카오 선물하기 큐레이터 활동의 일환으로, 주문 발생 시 일정액의 수수료를 제공받습니다.
