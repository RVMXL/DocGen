#!/usr/bin/env python3
"""DocGen — GitHub social preview (1280×640), основной язык репозитория — английский.

Запуск: python3 tools/make-social-preview.py   (из корня репозитория)
Обновляет .github/social-preview.png и .github/assets/social-preview.png.
"""
from __future__ import annotations
import importlib.util
import os
from PIL import Image, ImageDraw, ImageFont

_spec = importlib.util.spec_from_file_location(
    "make_icons", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make-icons.py"))
_mi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mi)
v_gradient, draw_glyph, S = _mi.v_gradient, _mi.draw_glyph, _mi.S
BG_TOP, BG_BOT = _mi.BG_TOP, _mi.BG_BOT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

W, H = 1280, 640
FONTS = "/usr/share/fonts/truetype/liberation"
# реальные цифры каталога (src/data: COUNTRIES, allTemplates)
COUNTRIES_N, TEMPLATES_N = 38, 1295


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def pill(d: ImageDraw.ImageDraw, x: int, y: int, text: str, fnt: ImageFont.FreeTypeFont) -> int:
    """Скруглённый бейдж; возвращает ширину для раскладки цепочки."""
    pad_x, pad_y = 26, 14
    l, t, r, b = d.textbbox((0, 0), text, font=fnt)
    tw, th = r - l, b - t
    box = [x, y, x + tw + pad_x * 2, y + th + pad_y * 2 + 2]
    d.rounded_rectangle(box, radius=(th + pad_y * 2 + 2) // 2, outline=(90, 90, 90), width=3)
    d.text((x + pad_x - l, y + pad_y - t), text, font=fnt, fill=(237, 237, 237))
    return (box[2] - box[0]) + 18


def main() -> None:
    im = v_gradient((W, H), BG_TOP, BG_BOT).convert("RGBA")
    d = ImageDraw.Draw(im)

    # крупный документ слева (тот же глиф, что в иконке)
    g = draw_glyph(S, (262, 208, 762, 816), fold=104)
    g = g.resize((420, 420), Image.LANCZOS)
    im.alpha_composite(g, (96, 110))

    tx = 560
    max_w = W - tx - 56

    def fit(text: str, path: str, start: int, width: int) -> tuple[ImageFont.FreeTypeFont, int]:
        """Подбирает размер шрифта, чтобы текст гарантированно влезал по ширине."""
        size = start
        while size > 12:
            f = ImageFont.truetype(os.path.join(FONTS, path), size)
            l, _, r, _ = d.textbbox((0, 0), text, font=f)
            if r - l <= width:
                return f, size
            size -= 2
        return ImageFont.truetype(os.path.join(FONTS, path), 12), 12

    title = ImageFont.truetype(os.path.join(FONTS, "LiberationSans-Bold.ttf"), 126)
    tag1_f, _ = fit("Official documents, generated right on your device",
                    "LiberationSans-Regular.ttf", 42, max_w)
    tag2_f, _ = fit("DOCX and PDF from a simple form — no servers, no accounts",
                    "LiberationSans-Regular.ttf", 42, max_w)

    d.text((tx, 148), "DocGen", font=title, fill=(255, 255, 255))
    d.text((tx + 4, 316), "Official documents, generated right on your device", font=tag1_f, fill=(200, 200, 200))
    d.text((tx + 4, 386), "DOCX and PDF from a simple form — no servers, no accounts", font=tag2_f, fill=(160, 160, 160))

    # бейджи: цепочка должна целиком влезать в max_w — подбираем размер
    labels = [f"{COUNTRIES_N} countries", f"{TEMPLATES_N:,} templates".replace(",", " "), "100% offline"]
    psize = 30
    while psize > 12:
        pf = ImageFont.truetype(os.path.join(FONTS, "LiberationSans-Bold.ttf"), psize)
        l, t, r, b = d.textbbox((0, 0), labels[0], font=pf)
        th = b - t
        total = sum(d.textbbox((0, 0), s, font=pf)[2] - l + 52 for s in labels) - 18
        if total <= max_w:
            break
        psize -= 2
    x, y = tx + 4, 490
    for s in labels:
        x += pill(d, x, y, s, pf)

    im.convert("RGB").save(P(".github", "social-preview.png"))
    im.convert("RGB").save(P(".github", "assets", "social-preview.png"))
    print(f"OK: social-preview.png (EN) 1280×640, теглайн {tag1_f.size}px, бейджи {psize}px")


if __name__ == "__main__":
    main()
