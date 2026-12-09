#!/usr/bin/env python3
"""DocGen — генерация иконок приложения.

Палитра «в оттенках прежней иконки Capacitor»: тёмный графит + белый.
Глиф — документ (лист с загнутым уголком и строками текста), монохром.

Запуск: python3 tools/make-icons.py   (из корня репозитория)

Обновляет:
  - android/app/src/main/res/mipmap-*/ic_launcher.png        (квадрат со скруглением)
  - android/app/src/main/res/mipmap-*/ic_launcher_round.png  (круг)
  - android/app/src/main/res/mipmap-*/ic_launcher_foreground.png (глиф, adaptive 108dp)
  - android/app/src/main/res/values/ic_launcher_background.xml
  - desktop/build/icon.png (512) и icon.ico (16…256)
  - public/logo.png (favicon 64)
  - mobile-assets/icon-only.png (мастер 1024, full-bleed — источник @capacitor/assets)
"""
from __future__ import annotations
import os
from PIL import Image, ImageDraw

S = 1024  # размер мастер-канвы

# палитра (оттенки прежней иконки: графит + белый)
BG_TOP = (52, 52, 52)
BG_BOT = (34, 34, 34)
SHEET = (255, 255, 255)
FOLD = (206, 206, 206)
LINE_STRONG = (72, 72, 72)
LINE_SOFT = (170, 170, 170)
ADAPTIVE_BG_HEX = "#2D2D2D"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)


def v_gradient(size: tuple[int, int], top: tuple, bottom: tuple) -> Image.Image:
    w, h = size
    im = Image.new("RGB", (1, h))
    px = im.load()
    for y in range(h):
        t = y / (h - 1)
        px[0, y] = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return im.resize((w, h))


def draw_glyph(canvas: int, sheet_box: tuple[int, int, int, int], fold: int) -> Image.Image:
    """Белый лист с загнутым правым-верхним уголком и строками. Прозрачный фон."""
    layer = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    x1, y1, x2, y2 = sheet_box
    rad = round((x2 - x1) * 0.064)

    # маска листа: скруглённый прямоугольник минус уголок
    mask = Image.new("L", (canvas, canvas), 0)
    dm = ImageDraw.Draw(mask)
    dm.rounded_rectangle(sheet_box, radius=rad, fill=255)
    dm.polygon([(x2 - fold, y1), (x2, y1), (x2, y1 + fold)], fill=0)

    sheet = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    sheet.paste(SHEET + (255,), (0, 0), mask)
    layer.alpha_composite(sheet)

    # загнутый уголок (треугольник «под сгибом»)
    dg = ImageDraw.Draw(layer)
    dg.polygon([(x2 - fold, y1), (x2 - fold, y1 + fold), (x2, y1 + fold)], fill=FOLD + (255,))

    # строки текста
    lw = x2 - x1
    inset = round(lw * 0.12)
    lx1, lx2 = x1 + inset, x2 - inset
    row_h = round(lw * 0.082)
    gap = round(row_h * 0.95)
    first_y = y1 + fold + round(lw * 0.135)
    rows = [(0.62, LINE_STRONG), (1.0, LINE_SOFT), (1.0, LINE_SOFT), (1.0, LINE_SOFT), (0.66, LINE_SOFT)]
    y = first_y
    for k, (wfrac, color) in enumerate(rows):
        if y + row_h > y2 - round(lw * 0.10):
            break
        bx2 = lx1 + round((lx2 - lx1) * wfrac) if k > 0 else lx1 + round((lx2 - lx1) * wfrac)
        dg.rounded_rectangle([lx1, y, bx2, y + row_h], radius=row_h // 2, fill=color + (255,))
        y += row_h + gap
    return layer


def master_tile(radius_frac: float) -> Image.Image:
    """1024: тёмный градиентный скруглённый квадрат + глиф (слегка за пределы центра)."""
    im = v_gradient((S, S), BG_TOP, BG_BOT).convert("RGBA")
    # скругление
    r = round(S * radius_frac)
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, S - 1, S - 1], radius=r, fill=255)
    tile = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    tile.paste(im, (0, 0), m)
    g = draw_glyph(S, (262, 208, 762, 816), fold=104)
    tile.alpha_composite(g)
    return tile


def master_fullbleed() -> Image.Image:
    """1024 full-bleed (без скругления) — источник для @capacitor/assets и adaptive-фона."""
    im = v_gradient((S, S), BG_TOP, BG_BOT).convert("RGBA")
    im.alpha_composite(draw_glyph(S, (262, 208, 762, 816), fold=104))
    return im


def foreground(canvas: int) -> Image.Image:
    """Глиф по центру прозрачной канвы (adaptive-слой). Контент в безопасной зоне ~64%."""
    g = draw_glyph(S, (262, 208, 762, 816), fold=104)
    target_h = round(canvas * 0.64)
    scale = target_h / (816 - 208)
    g2 = g.resize((round(S * scale), round(S * scale)), Image.LANCZOS)
    off = ((canvas - g2.width) // 2, (canvas - g2.height) // 2)
    out = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    out.alpha_composite(g2, off)
    return out


def circle(im: Image.Image) -> Image.Image:
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (0, 0), m)
    return out


def main() -> None:
    tile = master_tile(0.225)          # скруглённый квадрат
    full = master_fullbleed()          # full-bleed квадрат
    rnd = circle(master_tile(0.5))     # круглый (радиус 50% → круг)

    # Android: плотности mipmap (36…192) + adaptive foreground (108dp × плотность)
    densities = {
        "ldpi": 36, "mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192,
    }
    fg_sizes = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}
    for dpi, size in densities.items():
        d = P("android", "app", "src", "main", "res", f"mipmap-{dpi}")
        os.makedirs(d, exist_ok=True)
        tile.resize((size, size), Image.LANCZOS).save(P(d, "ic_launcher.png"))
        rnd.resize((size, size), Image.LANCZOS).save(P(d, "ic_launcher_round.png"))
        if dpi in fg_sizes:
            foreground(fg_sizes[dpi]).save(P(d, "ic_launcher_foreground.png"))
        print(f"mipmap-{dpi}: {size}px")

    # фон adaptive-иконки — графит (был #FFFFFF)
    with open(P("android", "app", "src", "main", "res", "values", "ic_launcher_background.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
                f'    <color name="ic_launcher_background">{ADAPTIVE_BG_HEX}</color>\n</resources>\n')

    # Desktop: PNG 512 + ICO 16…256
    d512 = tile.resize((512, 512), Image.LANCZOS)
    d512.save(P("desktop", "build", "icon.png"))
    d256 = tile.resize((256, 256), Image.LANCZOS)
    d256.save(P("desktop", "build", "icon.ico"), format="ICO",
              sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])

    # favicon / логотип 64
    tile.resize((64, 64), Image.LANCZOS).save(P("public", "logo.png"))

    # мастер для @capacitor/assets
    full.save(P("mobile-assets", "icon-only.png"))

    print("OK: иконки перегенерированы (графит + белый документ)")


if __name__ == "__main__":
    main()
