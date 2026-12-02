"""Lesson 17: simplified slide visuals (one big visual per slide) + captioned memes.

Usage: l17_simple.py <repo_root>
Writes lesson17/simple/*.png (matplotlib, deck palette, IBM Plex from fonts/) and lesson17/memes/*.jpg.
Sizes follow the free area of the slide in pt (content block 648 x 228 pt between title and conclusion box).
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
from PIL import Image

ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "lesson17/simple"); os.makedirs(OUT, exist_ok=True)
MEMES = os.path.join(ROOT, "lesson17/memes")
for f in os.listdir(os.path.join(ROOT, "fonts")):
    fm.fontManager.addfont(os.path.join(ROOT, "fonts", f))
SANS, MONO = "IBM Plex Sans", "IBM Plex Mono"

BG = "#181a19"; FG = "#c9cdd1"; GR = "#3a3f44"; CARD = "#1e2124"; WH = "#e6e8eb"
OR = "#f97316"; TE = "#4fd1c5"; GY = "#9aa1ab"; DK = "#181a19"
plt.rcParams.update({"figure.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "font.family": SANS})


class Canvas:
    """Coordinates in slide pt; font sizes in slide pt (rendered at 2.5x for crisp output)."""

    def __init__(self, w, h, k=2.5):
        self.w, self.h, self.k = w, h, k
        self.f = plt.figure(figsize=(w * k / 72, h * k / 72))
        self.ax = self.f.add_axes([0, 0, 1, 1]); self.ax.set_xlim(0, w); self.ax.set_ylim(0, h); self.ax.axis("off")

    def t(self, x, y, s, pt, color=FG, ha="left", va="center", bold=False, mono=False, **kw):
        self.ax.text(x, y, s, fontsize=pt * self.k, color=color, ha=ha, va=va, family=MONO if mono else SANS,
                     fontweight="bold" if bold else "normal", **kw)

    def rect(self, x, y, w, h, color, r=0.0, ec=None, lw=0.0):
        self.ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=color,
                                         ec=ec or color, lw=lw * self.k))

    def save(self, name):
        self.f.savefig(os.path.join(OUT, name), dpi=72)
        plt.close(self.f); print("ok", name)


def s11_hailo():
    """Frame 25.2 ms split + two what-if bars (Amdahl after the NPU)."""
    c = Canvas(648, 228)
    x0, W, total = 150, 470, 25.2
    sx = W / total
    c.t(0, 214, "КАДР 1080p → ДЕТЕКЦІЇ · Pi 5 + Hailo-8 · p50", 8, GY, mono=True, bold=True)
    # main bar
    y, h = 150, 46
    segs = [(13.8, OR, "JPEG-декод · CPU", "13.8 мс", WH), (1.6, GR, "", "", FG), (9.8, TE, "Hailo-8", "9.8 мс", DK)]
    x = x0
    for v, col, lab, val, tc in segs:
        c.rect(x, y, v * sx - 1.5, h, col)
        if lab:
            c.t(x + 10, y + h * 0.66, lab, 10.5, tc, bold=True)
            c.t(x + 10, y + h * 0.28, val, 15, tc, bold=True)
        x += v * sx
    c.t(x0 - 12, y + h / 2, "25.2 мс", 22, WH, ha="right", bold=True)
    c.t(x0 - 12, y + h / 2 - 20, "кадр із файлу JPEG", 9, GY, ha="right")
    # measured camera mode (NV12 from ISP, no JPEG): pre 2.27 + Hailo 10.99 (PCIe Gen2) + post 0.16 = 13.4 ms
    yy = 84; x = x0
    for v, col in ((2.27, OR), (10.99, TE), (0.16, GR)):
        c.rect(x, yy, v * sx - 1.0, 30, col); x += v * sx
    c.t(x0 + 2.27 * sx + 8, yy + 15, "Hailo-8 · 11.0", 9.5, DK, bold=True)
    c.t(x + 10, yy + 15, "×1.9", 22, TE, bold=True)
    c.t(x + 70, yy + 15, "13.4 мс · виміряно", 11, FG)
    c.t(x0 - 12, yy + 15, "кадр із камери NV12\n(без JPEG, PCIe Gen2)", 9.5, FG, ha="right", linespacing=1.15)
    # what-if
    for yy, v, col, lab, gain in ((30, 15.4, GY, "NPU рахує\nза 0 мс", "×1.6"),):
        c.rect(x0, yy, v * sx, 30, col)
        c.t(x0 + v * sx + 10, yy + 15, gain, 22, col, bold=True)
        c.t(x0 + v * sx + 70, yy + 15, f"{v} мс", 11, FG)
        c.t(x0 - 12, yy + 15, lab, 9.5, FG, ha="right", linespacing=1.15)
    c.save("p11_hailo_frame.png")


def s12_orin():
    """Same engine, three numbers: trtexec vs in-frame with DVFS vs with jetson_clocks."""
    c = Canvas(400, 228)
    c.t(0, 214, "ТОЙ САМИЙ ENGINE · YOLO26n FP16 · Orin Nano", 8, GY, mono=True, bold=True)
    x0, W, vmax = 0, 300, 13.0
    rows = [(140, 4.14, TE, "trtexec, лише engine"), (78, 13.0, OR, "у кадрі · типовий DVFS"),
            (16, 4.59, TE, "у кадрі · jetson_clocks")]
    for y, v, col, lab in rows:
        c.t(x0, y + 42, lab, 10, FG)
        c.rect(x0, y, v / vmax * W, 32, col)
        c.t(x0 + v / vmax * W + 8, y + 16, f"{v:.1f} мс" if v >= 10 else f"{v:.2f} мс", 18, col, bold=True)
    c.save("p12_orin_dvfs.png")


def s18_export():
    """Three export decisions as big cards + one line of code."""
    c = Canvas(648, 228)
    cards = [("01 · OPSET", "17", "під найслабший компілятор:\nNPU читають не всі версії"),
             ("02 · ФОРМИ", "статичні", "dynamic: 368 → 471 вузол;\nNPU і DLA динаміку не беруть"),
             ("03 · NMS У ГРАФІ", "0.477 → 0.388", "nms=True запікає conf 0.25:\nмінус 9 пунктів mAP")]
    cw, gap = 208, 12
    for i, (hd, big, body) in enumerate(cards):
        x = i * (cw + gap)
        c.rect(x, 52, cw, 170, CARD, r=8, ec=GR, lw=0.6)
        c.t(x + 14, 202, hd, 8.5, GY, mono=True, bold=True)
        col = OR if i == 2 else TE
        c.t(x + 14, 150, big, 26 if len(big) < 10 else 21, col, bold=True)
        c.t(x + 14, 88, body, 9.5, FG, va="center", linespacing=1.3)
    c.rect(0, 0, 648, 36, CARD, r=6, ec=GR, lw=0.6)
    c.t(14, 18, 'm.export(format="onnx", opset=17, dynamic=False, nms=False)', 11, TE, mono=True)
    c.save("p18_export_cards.png")


def memes():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.argv = [sys.argv[0], os.path.join(ROOT, "lesson12")]
    from l12_gen2 import classic
    for name, top, bottom in [("m12_gpu_nap", "Поки CPU декодує JPEG", "GPU скидає частоту і дрімає")]:
        im = Image.open(os.path.join(MEMES, "versions", name + "_v2.png")).convert("RGB").resize((1100, 1100), Image.LANCZOS)
        classic(im, top, bottom).save(os.path.join(MEMES, name.split("_")[0] + ".jpg"), quality=92)
        print("meme", name)


if __name__ == "__main__":
    s11_hailo(); s12_orin(); s18_export(); memes()
