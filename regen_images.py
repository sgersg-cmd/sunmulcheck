#!/usr/bin/env python3
"""products.json 의 상품 이미지를 화면 표시용 고해상도(IMG_SIZE)로 다시 내려받는다.

카드 사진을 크게 보여주기 때문에 260px 썸네일로는 흐릿하다.
  python3 regen_images.py
products.json 은 건드리지 않고 assets/p/*.webp 만 갱신한다.

- 카카오 상품: products.json 의 imageSource (원본 1000x1000) 에서 내려받는다.
- 쿠팡 상품: 쿠팡 페이지가 403 이라 2호 영상 만들 때 받아 둔 로컬 원본을 쓴다.
"""
import io
import json
import os
import urllib.error
import urllib.request

from PIL import Image, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PRODUCTS = os.path.join(HERE, "products.json")
IMG_DIR = os.path.join(HERE, "assets", "p")
IMG_SIZE = 900
UA = {"User-Agent": "Mozilla/5.0 (compatible; sunmulcheck-page/1.0)"}

# 쿠팡 상품은 상세페이지가 403 이라 로컬 원본을 쓴다 (1620x1620).
LOCAL_SRC = {
    "jpZAmobGnc": os.path.join(ROOT, "projects", "gift-shorts", "work", "v10", "img", "plate.jpg"),
}


def to_webp(im, path):
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGB")
    im.thumbnail((IMG_SIZE, IMG_SIZE), Image.LANCZOS)
    im.save(path, "WEBP", quality=82, method=6)
    return im.size


def main():
    os.makedirs(IMG_DIR, exist_ok=True)
    with open(PRODUCTS, encoding="utf-8") as f:
        products = json.load(f)

    for p in products:
        code = p["code"]
        name = os.path.basename(p["image"])
        path = os.path.join(IMG_DIR, name)
        old = f"{os.path.getsize(path)//1024}KB" if os.path.exists(path) else "-"
        try:
            src = LOCAL_SRC.get(code)
            if src:
                with open(src, "rb") as f:
                    raw = f.read()
            else:
                req = urllib.request.Request(p["imageSource"], headers=UA)
                with urllib.request.urlopen(req, timeout=40) as r:
                    raw = r.read()
            size = to_webp(Image.open(io.BytesIO(raw)), path)
            print(f"  {code:<12} {p['no']}번  {len(raw)//1024:>4}KB -> {size[0]}x{size[1]} "
                  f"{os.path.getsize(path)//1024:>3}KB (was {old})")
        except (urllib.error.URLError, OSError, ValueError) as e:
            print(f"  {code:<12} {p['no']}번  FAILED ({e}) — 기존 파일 유지")


if __name__ == "__main__":
    main()
