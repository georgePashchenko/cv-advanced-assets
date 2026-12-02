"""Lesson 17: captions on classic meme templates (lesson17/memes/templates/*.jpg, from imgflip get_memes).

Usage: l17_memes.py <repo_root>  -> lesson17/memes/c_<name>.jpg
Text boxes are fractions of the template (x0, y0, x1, y1); style "impact" = white Impact with black outline,
"plain" = black bold sans on a light background. Long text wraps and shrinks to fit the box.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = sys.argv[1]
T = os.path.join(ROOT, "lesson17/memes/templates")
OUT = os.path.join(ROOT, "lesson17/memes")
IMPACT, BOLD = "C:/Windows/Fonts/impact.ttf", "C:/Windows/Fonts/segoeuib.ttf"


def wrap(d, text, font, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= width or not cur:
                cur = t
            else:
                lines.append(cur); cur = w
        lines.append(cur)
    return "\n".join(lines)


def put(im, box, text, style="impact", align="center", valign="center", maxpt=None):
    d = ImageDraw.Draw(im)
    W, H = im.size
    x0, y0, x1, y1 = box[0] * W, box[1] * H, box[2] * W, box[3] * H
    bw, bh = (x1 - x0) * 0.94, (y1 - y0) * 0.92
    if style == "impact":
        text = text.upper()
    path = IMPACT if style == "impact" else BOLD
    size = int(maxpt or bh)
    while size > 8:
        f = ImageFont.truetype(path, size)
        t = wrap(d, text, f, bw)
        sw = max(2, size // 13) if style == "impact" else 0
        l, t0, r, b = d.multiline_textbbox((0, 0), t, font=f, align=align, spacing=size * 0.08, stroke_width=sw)
        if r - l <= bw and b - t0 <= bh:
            break
        size -= 2
    cx = (x0 + x1) / 2 - (r - l) / 2 - l if align == "center" else x0 + (x1 - x0 - bw) / 2 - l
    cy = {"center": (y0 + y1) / 2 - (b - t0) / 2, "top": y0 + (y1 - y0 - bh) / 2, "bottom": y1 - (y1 - y0 - bh) / 2 - (b - t0)}[valign] - t0
    if style == "impact":
        d.multiline_text((cx, cy), t, font=f, fill="white", stroke_width=sw, stroke_fill="black", align=align, spacing=size * 0.08)
    else:
        d.multiline_text((cx, cy), t, font=f, fill="black", align=align, spacing=size * 0.08)
    return im


def load(name, scale=1.0):
    im = Image.open(os.path.join(T, name + ".jpg")).convert("RGB")
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    return im


def drake():
    im = load("drake")
    put(im, (0.52, 0.02, 0.98, 0.48), "Обирати плату за TOPS:\n157 проти 67", "plain")
    put(im, (0.52, 0.52, 0.98, 0.98), "Обирати за мілісекундами своєї моделі: ×1.1", "plain")
    return im


def gru():
    im = load("gru", 2.0)
    for box, t in (((0.275, 0.05, 0.485, 0.46), "Просимо в ONNX Runtime TensorRT"),
                   ((0.775, 0.05, 0.985, 0.46), "Сесія створилась без винятку"),
                   ((0.275, 0.60, 0.485, 0.97), "Граф рахує CUDA: 6.6 мс"),
                   ((0.775, 0.60, 0.985, 0.97), "Граф рахує CUDA: 6.6 мс")):
        put(im, box, t, "plain")
    return im


def anakin():
    im = load("anakin", 1.4)
    put(im, (0.02, 0.33, 0.48, 0.49), "Я прискорив engine у 4.7 раза", valign="bottom")
    put(im, (0.52, 0.33, 0.98, 0.49), "І кадр теж, так?", valign="bottom")
    put(im, (0.52, 0.83, 0.98, 0.99), "Кадр теж, так?", valign="bottom")
    return im


def cat():
    im = load("cat", 2.0)
    W, H = im.size
    im = im.crop((0, int(0.155 * H), W, H))
    band = Image.new("RGB", (W, int(0.36 * im.height)), "white")
    out = Image.new("RGB", (W, band.height + im.height), "white")
    out.paste(band, (0, 0)); out.paste(im, (0, band.height))
    put(out, (0.01, 0.0, 0.49, band.height / out.height), "NMS на GPU точно буде швидшим!", "plain")
    put(out, (0.51, 0.0, 0.99, band.height / out.height), "GPU: 1.9–64 мс\nCPU: 0.36–12 мс", "plain")
    return out


def fine():
    im = load("fine", 2.2)
    d = ImageDraw.Draw(im); W, H = im.size
    d.rounded_rectangle((0.555 * W, 0.025 * H, 0.975 * W, 0.19 * H), radius=int(0.04 * H), fill="white")   # закрити англійський текст у бульбашці
    put(im, (0.56, 0.02, 0.96, 0.15), "Все гаразд.", "plain")
    put(im, (0.02, 0.62, 0.50, 0.98), "Pi 5 за 20 с на CPU: 83 °C", valign="bottom")
    put(im, (0.52, 0.62, 0.98, 0.98), "інференс 127 → 140 мс", valign="bottom")
    return im


def pigeon():
    im = load("pigeon")
    put(im, (0.62, 0.0, 1.0, 0.13), "95 % шарів у FP16")
    put(im, (0.02, 0.44, 0.58, 0.60), "Експорт quantize=8")
    put(im, (0.05, 0.84, 0.95, 0.99), "Це INT8?", valign="bottom")
    return im


def boyfriend():
    im = load("boyfriend")
    put(im, (0.02, 0.70, 0.46, 0.97), "Batch на 4 камери:\np99 27 мс")
    put(im, (0.44, 0.30, 0.74, 0.46), "Мій трекер")
    put(im, (0.64, 0.70, 1.0, 0.97), "По одному:\np99 2.2 мс")
    return im


def boromir():
    im = load("boromir", 2.4)
    put(im, (0.02, 0.01, 0.98, 0.24), "Не можна просто так взяти", valign="top")
    put(im, (0.02, 0.74, 0.98, 0.99), "і звітувати середнє", valign="bottom")
    return im


if __name__ == "__main__":
    for fn in (drake, gru, anakin, cat, fine, pigeon, boyfriend, boromir):
        im = fn()
        im.thumbnail((1400, 1400))
        im.save(os.path.join(OUT, f"c_{fn.__name__}.jpg"), quality=92)
        print("ok", fn.__name__, im.size)
