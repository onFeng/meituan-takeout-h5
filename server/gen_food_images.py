"""根据数据库里的菜名 / 店名，生成带文字的主题图片（SVG），并写回数据库。

设计：渐变背景 + 半透明装饰圆 + 菜名大字，风格统一，一眼能看出是什么菜。
图片直接生成到网站目录 /opt/app/web/images/gen/，不需要重新构建前端。

用法（服务器 /opt/app/server 下）：
    source .venv/bin/activate
    python gen_food_images.py
"""
import os

from database import SessionLocal
import models

WEB_DIR = "/opt/app/web/images/gen"

# 渐变色板：同一道菜每次生成颜色一致（按顺序取）
PALETTES = [
    ("#FFE082", "#FFB300"),  # 琥珀
    ("#FFCCBC", "#FF8A65"),  # 珊瑚
    ("#B3E5FC", "#29B6F6"),  # 天蓝
    ("#D7CCC8", "#8D6E63"),  # 奶茶
    ("#F8BBD0", "#EC407A"),  # 粉桃
    ("#FFE0B2", "#FB8C00"),  # 橙黄
    ("#C8E6C9", "#43A047"),  # 青绿
    ("#E1BEE7", "#8E24AA"),  # 淡紫
    ("#FFF9C4", "#FFD54F"),  # 柠檬
    ("#B2DFDB", "#00897B"),  # 青瓷
]

FONT = "PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"

# 不替换的店铺（已经放了真实宣传图）
KEEP_STORES = ["潮汕"]


def esc(text):
    """转义 XML 特殊字符，避免菜名里的 & < > 破坏 SVG"""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def wrap(text, per_line):
    """按字数折行，最多两行，超长截断加省略号"""
    text = str(text)
    lines = [text[i:i + per_line] for i in range(0, len(text), per_line)]
    if len(lines) > 2:
        lines = [lines[0], lines[1][: per_line - 1] + "…"]
    return lines


def food_svg(title, idx, width=400, height=400, per_line=5, font_size=46):
    c1, c2 = PALETTES[idx % len(PALETTES)]
    lines = wrap(title, per_line)
    start_y = height // 2 + 8 if len(lines) == 1 else height // 2 - 18
    texts = ""
    for i, line in enumerate(lines):
        texts += (
            f'<text x="{width // 2}" y="{start_y + i * (font_size + 12)}" '
            f'font-size="{font_size}" font-weight="700" fill="#3A2A18" '
            f'text-anchor="middle" font-family="{FONT}">{esc(line)}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
        f"</linearGradient></defs>"
        f'<rect width="{width}" height="{height}" fill="url(#g)"/>'
        f'<circle cx="{width // 2}" cy="{height // 2}" r="{int(height * 0.38)}" fill="#ffffff" opacity="0.35"/>'
        f'<circle cx="{int(width * 0.88)}" cy="{int(height * 0.16)}" r="{int(height * 0.11)}" fill="#ffffff" opacity="0.25"/>'
        f'<circle cx="{int(width * 0.12)}" cy="{int(height * 0.85)}" r="{int(height * 0.14)}" fill="#ffffff" opacity="0.2"/>'
        f"{texts}</svg>"
    )


def store_svg(name, idx, width=400, height=260, per_line=6, font_size=40):
    c1, c2 = PALETTES[idx % len(PALETTES)]
    lines = wrap(name, per_line)
    start_y = height // 2 + 6 if len(lines) == 1 else height // 2 - 14
    texts = ""
    for i, line in enumerate(lines):
        texts += (
            f'<text x="{width // 2}" y="{start_y + i * (font_size + 10)}" '
            f'font-size="{font_size}" font-weight="700" fill="#3A2A18" '
            f'text-anchor="middle" font-family="{FONT}">{esc(line)}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
        f"</linearGradient></defs>"
        f'<rect width="{width}" height="{height}" fill="url(#g)"/>'
        f'<circle cx="{width // 2}" cy="{height // 2}" r="{int(height * 0.5)}" fill="#ffffff" opacity="0.3"/>'
        f'<circle cx="{int(width * 0.9)}" cy="{int(height * 0.2)}" r="{int(height * 0.16)}" fill="#ffffff" opacity="0.25"/>'
        f"{texts}</svg>"
    )


def main():
    os.makedirs(WEB_DIR, exist_ok=True)
    db = SessionLocal()
    try:
        foods = db.query(models.Food).order_by(models.Food.id).all()
        for i, food in enumerate(foods):
            filename = f"food-{food.id}.svg"
            with open(os.path.join(WEB_DIR, filename), "w", encoding="utf-8") as fp:
                fp.write(food_svg(food.title, i))
            food.pic = f"/images/gen/{filename}"

        stores = db.query(models.Store).order_by(models.Store.id).all()
        kept = 0
        for i, store in enumerate(stores):
            if any(k in (store.name or "") for k in KEEP_STORES):
                kept += 1
                continue
            filename = f"store-{store.id}.svg"
            with open(os.path.join(WEB_DIR, filename), "w", encoding="utf-8") as fp:
                fp.write(store_svg(store.name, i))
            store.image = f"/images/gen/{filename}"

        db.commit()
        print(f"菜品图 {len(foods)} 张、店铺图 {len(stores) - kept} 张已生成")
        print(f"输出目录：{WEB_DIR}")
        if kept:
            print(f"保留真实宣传图的店铺：{kept} 家")
    finally:
        db.close()


if __name__ == "__main__":
    main()
