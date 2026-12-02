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
    # measured camera mode (NV12 from ISP, no JPEG): pre 2.26 + Hailo 9.71 (PCIe Gen3) + post 0.16 = 12.1 ms
    yy = 84; x = x0
    for v, col in ((2.26, OR), (9.71, TE), (0.16, GR)):
        c.rect(x, yy, v * sx - 1.0, 30, col); x += v * sx
    c.t(x0 + 2.26 * sx + 8, yy + 15, "Hailo-8 · 9.7", 9.5, DK, bold=True)
    c.t(x + 10, yy + 15, "×2.1", 22, TE, bold=True)
    c.t(x + 70, yy + 15, "12.1 мс · виміряно", 11, FG)
    c.t(x0 - 12, yy + 15, "кадр із камери NV12\n(без JPEG, виміряно)", 9.5, FG, ha="right", linespacing=1.15)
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


def panel(name, items, w=248, h=220):
    """Side fact panel: three blocks (caps header, big value, one-line explanation) in one card."""
    c = Canvas(w, h)
    c.rect(0.5, 0.5, w - 1, h - 1, CARD, r=8, ec=GR, lw=0.6)
    bh = h / len(items)
    for i, (hd, val, col, body) in enumerate(items):
        top = h - i * bh
        if i:
            c.rect(12, top, w - 24, 0.6, GR)
        c.t(14, top - 15, hd, 7.5, GY, mono=True, bold=True)
        c.t(14, top - 37, val, 19 if len(val) < 14 else 16, col, bold=True)
        c.t(14, top - 59, body, 8.8, FG)
    c.save(name)


def strip(name, cols, w=648, h=36, box=True):
    """Row of short facts under a figure: (caps header, text) per column."""
    c = Canvas(w, h)
    cw = w / len(cols)
    for i, (hd, body) in enumerate(cols):
        x = i * cw
        if not box:
            c.t(x + cw / 2, h / 2, body, 9, FG, ha="center"); continue
        c.rect(x + 2, 1, cw - 4, h - 2, CARD, r=6, ec=GR, lw=0.6)
        if hd:
            c.t(x + 12, h - 11, hd, 7, GY, mono=True, bold=True)
            c.t(x + 12, 11, body, 8.8, FG)
        else:
            c.t(x + 12, h / 2, body, 9, FG)
    c.save(name)


def facts():
    panel("f12_tops.png", [("ЗАЯВЛЕНО · ORIN NX", "157 TOPS", GY, "GPU + DLA, розріджений INT8"),
                           ("БАЧИТЬ FP16-ENGINE", "≈ 19 TOPS", TE, "лише GPU, dense, FP16 — оцінка ÷2"),
                           ("4-ТА ЗНИЖКА", "завантаження", OR, "batch 1, малі шари, межа пам'яті")])
    panel("f16_parity.png", [("OPENVINO CPU · ТИПОВО bf16", "98.8 → 100 %", OR, "збіг детекцій, коли явно f32"),
                             ("TENSORRT «FP32» = TF32", "99.8 → 100 %", OR, "збіг без TF32; FP16 — 99.8 %"),
                             ("КРИТЕРІЙ ЗВІРКИ", "IoU ≥ 0.9", TE, "і той самий клас; малі цілі окремо")])
    panel("f22_runtimes.png", [("TENSORRT FP16", "0.62 мс", TE, "злиті шари, без Python між шарами"),
                               ("ORT CUDA · NUMPY-ВХІД", "6.6 мс", OR, "копії 4.9 МБ туди і 2.8 МБ назад"),
                               ("ORT CUDA · IOBINDING", "1.66 мс", TE, "той самий граф, буфери на GPU")])
    panel("f26_copies.png", [("ВХІД · CPU → GPU", "3.16 → 0.84 мс", TE, "uint8 1.2 МБ, ÷255 уже на GPU"),
                             ("ВИХІД · GPU → CPU", "1.78 → 0.01 мс", TE, "готові бокси 7 КБ замість 2.8 МБ"),
                             ("PINNED-ПАМ'ЯТЬ", "+2…7 %", GY, "стеля — PCIe x1, ≈ 1.5 ГБ/с")])
    panel("f32_watts.png", [("30 КАДР/С · 640 PX", "46 → 39 Вт", TE, "−15 % понад простій, PyTorch → TRT"),
                            ("МАКСИМАЛЬНИЙ ТЕМП", "0.42 → 0.10 Дж", TE, "на кадр ×4, але камера дає 30"),
                            ("ЧОМУ ТАК МАЛО", "55–62 Вт", OR, "GPU бере навіть при 2–5 % роботи")])
    panel("f33_thermal.png", [("ВИМІРЯНО · RTX 5090", "−0.7 % FPS", TE, "3 хв: 31 → 66 °C, τ ≈ 57 с"),
                              ("МОДЕЛЬ · ЗАКРИТИЙ КОРПУС", "−49 % FPS", OR, "25 Вт: поріг 85 °C через 198 с"),
                              ("МОДЕЛЬ · РАДІАТОР + ОБДУВ", "0 % FPS", TE, "плато ≈ 73 °C, нижче порогу")])
    for i, t in enumerate(["Orin NX проти Nano: TOPS ×2.3, FPS ×1.1", "просили TensorRT — сесія мовчки на CUDA",
                           "engine ×4.7, а кадр лише ×1.4"]):
        c = Canvas(187, 22); c.rect(0, 0, 187, 22, CARD); c.t(93.5, 11, t, 8.3, FG, ha="center"); c.save(f"f05_why{i}.png")
    strip("f14_map.png", [("ФІКСУЄМО В ЕКСПОРТІ", "opset, форми, NMS, ÷255 і RGB"),
                          ("INT8 ПРИХОДИТЬ ГОТОВИМ", "вузли Q/DQ із заняття 16"),
                          ("У GIT", "ONNX і команда збирання; engine — ні")])
    strip("f20_versions.png", [("TENSORRT 11.4.1", "на Jetson — лише з JetPack 7.2.2"),
                               ("JETPACK 7.2.1 · 6.2", "TensorRT 10.16.2 · 10.3"),
                               ("«ПЕРЕНОСНИЙ» ENGINE", "+15 % затримки")])


def f10_frames():
    """Whole frame from camera (NV12 → detections), p50, our boards."""
    w, h = 312, 142
    c = Canvas(w, h)
    c.rect(0.5, 0.5, w - 1, h - 1, CARD, r=8, ec=GR, lw=0.6)
    c.t(12, h - 13, "КАДР ІЗ КАМЕРИ → ДЕТЕКЦІЇ · НАШ ЗАМІР · p50", 7, GY, mono=True, bold=True)
    rows = [("Orin Nano · TRT FP16 · jetson_clocks", "YOLO26n", 9.5, TE), ("Pi 5 + Hailo-8 · PCIe Gen3", "YOLOv8s", 12.1, TE),
            ("Orange Pi 5 · NPU INT8 · 1 ядро", "YOLO26n", 32.1, TE), ("Pi 5 · лише CPU · NCNN", "YOLO26n", 70.9, OR)]
    for i, (lab, m, v, col) in enumerate(rows):
        y = h - 38 - i * 28
        c.t(12, y + 5, lab, 8.6, FG); c.t(12, y - 7, m, 7, GY, mono=True)
        c.rect(196, y - 8, 52 * min(v, 70.9) / 70.9 + 2, 16, col)
        c.t(w - 12, y, f"{v:.1f} мс", 10.5, col, ha="right", bold=True)
    c.save("f10_frames.png")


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
