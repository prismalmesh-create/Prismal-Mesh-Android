#!/usr/bin/env python3
"""Genera íconos, pantalla de carga y gráficos de Google Play desde el logo oficial.

Uso (desde la raíz del repo, con Pillow instalado: pip install pillow):
    python3 scripts/make-icons.py

Lee:  brand/logo-mark-original.png (logo puro, dorado, fondo transparente)
      brand/logo-full-dark.png     (logo con nombre para fondo oscuro)
Escribe en android/app/src/main/res y en brand/ (íconos de Google Play).
Si algún día cambias el logo, reemplaza esos archivos y vuelve a ejecutarlo.
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "android/app/src/main/res"
BG = (14, 14, 16, 255)  # #0E0E10

with Image.open(ROOT / "brand/logo-mark-original.png") as raw_mark:
    mark = raw_mark.convert("RGBA")
bb = mark.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
if bb is not None:
    mark = mark.crop(bb)  # recorta márgenes transparentes


def fit(img, box):
    """Escala img para que quepa en un cuadrado de lado `box`, sin deformarla."""
    r = box / max(img.size)
    return img.resize((max(1, round(img.width * r)), max(1, round(img.height * r))), Image.LANCZOS)


def centered(canvas, img):
    canvas.alpha_composite(img, ((canvas.width - img.width) // 2, (canvas.height - img.height) // 2))
    return canvas


def foreground(n):  # ícono adaptable: la marca queda dentro de la zona segura (≈ 60 %)
    return centered(Image.new("RGBA", (n, n), (0, 0, 0, 0)), fit(mark, n * 0.58))


def legacy(n, round_shape):
    c = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    mask = Image.new("L", (n * 4, n * 4), 0)
    d = ImageDraw.Draw(mask)
    if round_shape:
        d.ellipse((0, 0, n * 4 - 1, n * 4 - 1), fill=255)
    else:
        d.rounded_rectangle((0, 0, n * 4 - 1, n * 4 - 1), radius=n * 4 * 0.22, fill=255)
    mask = mask.resize((n, n), Image.LANCZOS)
    c.paste(Image.new("RGBA", (n, n), BG), (0, 0), mask)
    return centered(c, fit(mark, n * (0.56 if round_shape else 0.62)))


densities = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
for name, k in densities.items():
    d = RES / f"mipmap-{name}"
    foreground(round(108 * k)).save(d / "ic_launcher_foreground.png", optimize=True)
    legacy(round(48 * k), False).save(d / "ic_launcher.png", optimize=True)
    legacy(round(48 * k), True).save(d / "ic_launcher_round.png", optimize=True)

# Pantalla de carga: mismas medidas que los archivos existentes, fondo oscuro y marca al centro.
for f in RES.glob("drawable*/splash.png"):
    with Image.open(f) as existing:
        w, h = existing.size
    centered(Image.new("RGBA", (w, h), BG), fit(mark, min(w, h) * 0.34)).convert("RGB").save(f, optimize=True)

# Gráficos para la ficha de Google Play
store = centered(Image.new("RGBA", (512, 512), BG), fit(mark, 512 * 0.62))
store.convert("RGB").save(ROOT / "brand/play-store-icon-512.png", optimize=True)
full = Image.open(ROOT / "brand/logo-full-dark.png").convert("RGBA")
feat = centered(Image.new("RGBA", (1024, 500), BG), fit(full, 420))
feat.convert("RGB").save(ROOT / "brand/play-feature-graphic-1024x500.png", optimize=True)
print("Íconos y pantalla de carga generados.")
