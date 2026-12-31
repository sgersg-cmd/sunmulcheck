#!/usr/bin/env python3
"""projects/gift-shorts/products-batch1.json -> products.json (선물체크 링크 페이지용)

새 영상/상품이 생기면 products-batch1.json(또는 batch2.json)에 항목을 추가한 뒤
  python3 build_products.py
를 실행하면 products.json이 갱신됩니다.

주의: 이 스크립트는 products.json을 통째로 다시 만든다. 직접 넣은 항목·필드(예: 2027-01-01
08번에 넣은 "hidden": true, "status": "ended")는 사라지므로 함부로 재실행하지 말 것.
숨김이 필요하면 products.json을 직접 수정한다(index.html이 hidden: true 항목을 표시에서 뺀다).
"""
import io
import json
import os
import urllib.request

from PIL import Image, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True  # 일부 JPEG이 말단 몇 바이트 없이 내려와도 디코딩

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = [os.path.join(ROOT, "projects", "gift-shorts", "products-batch1.json")]
OUT = os.path.join(HERE, "products.json")
IMG_DIR = os.path.join(HERE, "assets", "p")
IMG_SIZE = 900  # 상품 사진 원본 크기(px). 화면 표시는 최대 448px(히어로), 고해상도 대비 2배
UA = {"User-Agent": "Mozilla/5.0 (compatible; sunmulcheck-page/1.0)"}

# code -> 페이지에 보여줄 짧은 제목 / 카테고리 / 한 줄 설명
META = {
    "k81c2Rmg": ("부이 폴딩 카메라", "가전·디지털", "SD카드·비즈스트랩·리더기 포함"),
    "edIRtcHJ": ("홀리데이 디너 무드 세트", "홈·리빙", "무드등 + 와인잔 2P"),
    "BBSFixY7": ("포미니 에어 바디 드라이어", "가전·디지털", "자동센서 냉온풍"),
    "aGMbRuG9": ("제니퍼룸 핸즈프리 스탠딩 드라이기 Pro", "가전·디지털", "BLDC · 집들이·결혼 선물"),
    "yyjj0Mry": ("빨간포션 에너지 드링크 6개입", "식품·디저트", "천연카페인·타우린"),
    "VT11tABn": ("주디앤 극세사 수면잠옷", "패션·뷰티", "48종 · 커플·신혼 선물"),
    "mQBJFpJg": ("단미 휴대용 미니 라면포트", "가전·디지털", "멀티쿠커 · 자취·캠핑"),
    "57XPF2Ms": ("곰돌이 회전 미니트리 풀세트", "홈·리빙", "무소음 · 연말 인테리어"),
    "5yfk6ZMI": ("쫀득 누니마카롱 8구 세트", "식품·디저트", "수제 뚱카롱 2종"),
    "zflgoEGi": ("엄마네한우 1++ 홈마카세 450g", "식품·디저트", "등심+차돌박이+살치살"),
    "sm0JEZNv": ("휴그 레트로 디지털 카메라", "가전·디지털", "6컬러 · SD카드·스트랩 포함"),
    "IOMoutfL": ("오아 듀얼미스트 무선 미니 가습기", "가전·디지털", "무드등 · 저소음"),
    "XxykwpDh": ("굿나잇21 유기농 허브티 차세트", "식품·디저트", "라벤더·캐모마일·루이보스"),
}

# 첫 화면 맨 위에 고정할 상품과 배지
PIN_FIRST = "k81c2Rmg"
PIN_BADGE = "NEW · 1호 영상"


def localize_image(code, url):
    """상품 이미지를 내려받아 260px webp로 저장하고, 페이지에서 쓸 경로를 돌려준다."""
    os.makedirs(IMG_DIR, exist_ok=True)
    rel = f"assets/p/{code}.webp"
    path = os.path.join(IMG_DIR, f"{code}.webp")
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return rel
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
        im = Image.open(io.BytesIO(raw))
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGB")
        im.thumbnail((IMG_SIZE, IMG_SIZE), Image.LANCZOS)
        im.save(path, "WEBP", quality=82, method=6)
        print(f"  image {code}: {len(raw)//1024}KB -> {os.path.getsize(path)//1024}KB")
        return rel
    except Exception as e:  # 실패하면 원본 URL을 그대로 쓴다
        print(f"  image {code}: download failed ({e}), using remote url")
        return url


def main():
    products = []
    for path in SRC:
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            products.extend(json.load(f))

    # 핀 상품을 맨 앞으로
    products.sort(key=lambda p: 0 if p["code"] == PIN_FIRST else 1)

    out = []
    for i, p in enumerate(products, start=1):
        title, category, note = META.get(
            p["code"], (p["name"][:40], "기타", "")
        )
        price = p["price"]
        out.append(
            {
                "no": f"{i:02d}",
                "code": p["code"],
                "title": title,
                "brand": p.get("brand", ""),
                "category": category,
                "note": note,
                "price": price["sellingPrice"],
                "listPrice": price["basicPrice"],
                "discount": price.get("discountRate", 0),
                "rating": (p.get("review") or {}).get("averageRating"),
                "reviews": (p.get("review") or {}).get("totalCount"),
                "image": localize_image(p["code"], p["images"]["main"]),
                "imageSource": p["images"]["main"],
                "link": p["curatorLink"],
                "badge": PIN_BADGE if p["code"] == PIN_FIRST else "",
            }
        )

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"wrote {OUT} ({len(out)} products)")


if __name__ == "__main__":
    main()
