#!/usr/bin/env python3
"""Draw the README banners and the social preview from the live counts in data/.

    pip install cairocffi
    python scripts/banner.py      # writes assets/banner-light.png, banner-dark.png, social-preview.png
"""
import json, math, pathlib
import cairocffi as cairo

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = lambda n: json.loads((ROOT / "data" / n).read_text())
DIR = D("directory.json")
N_SKILLS = len(D("skills.json"))
N_PROMPTS = len(D("prompts.json"))
N_MCP = sum(len(g["rows"]) + len(g["more"]) for s in DIR if s["page"].startswith("mcp/") for g in s["groups"])
N_TOOLS = sum(len(g["rows"]) + len(g["more"]) for s in DIR if s["page"].startswith("resources/") for g in s["groups"]) + len(D("services.json"))
CHECKED = "2026-12-12"

ORANGE = (0x10 / 255, 0xA3 / 255, 0x7F / 255)   # accent (Astra green); name kept so helpers match the sister repos
THEMES = {
    "light": dict(bg=(0.957, 0.961, 0.949), ink=(0.11, 0.12, 0.115), sub=(0.36, 0.38, 0.37), card=(1, 1, 1),
                  line=(0.84, 0.86, 0.84), term=(0.09, 0.11, 0.105), termtxt=(0.92, 0.94, 0.93), dot=(0.79, 0.81, 0.79)),
    "dark": dict(bg=(0.075, 0.09, 0.085), ink=(0.95, 0.96, 0.955), sub=(0.66, 0.70, 0.68), card=(0.13, 0.15, 0.145),
                 line=(0.24, 0.27, 0.26), term=(0.035, 0.045, 0.04), termtxt=(0.92, 0.94, 0.93), dot=(0.17, 0.20, 0.19)),
}

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

def text(c, s, x, y, size, color, family="Inter", weight=cairo.FONT_WEIGHT_NORMAL):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size); c.set_source_rgb(*color)
    c.move_to(x, y); c.show_text(s)
    return c.text_extents(s)[4]

LOGO = ROOT / "assets/brand/chatgpt-mask.png"   # ChatGPT mark (alpha mask), tinted per theme


def logo(c, x, y, size, color, alpha=1.0):
    """Draw the ChatGPT mark with its top-left at (x, y)."""
    m = cairo.ImageSurface.create_from_png(str(LOGO))
    c.save(); c.translate(x, y); c.scale(size / m.get_width(), size / m.get_height())
    c.set_source_rgba(*color, alpha); c.mask_surface(m, 0, 0); c.restore()


def candles(c, x, y, w, h, k, th):
    """A small candlestick chart for the card behind the terminal."""
    import random
    rnd = random.Random(7)
    p, bars = 50.0, []
    for _ in range(26):
        o = p; p += rnd.gauss(0.55, 2.2); cl = p
        bars.append((o, cl, max(o, cl) + abs(rnd.gauss(0, 1.3)), min(o, cl) - abs(rnd.gauss(0, 1.3))))
    lo = min(b[3] for b in bars); hi = max(b[2] for b in bars)
    Y = lambda v: y + h - (v - lo) / (hi - lo) * h
    bw = w / len(bars)
    for i, (o, cl, hh, ll) in enumerate(bars):
        col = ORANGE if cl >= o else (0.86, 0.38, 0.36)
        cx = x + i * bw + bw / 2
        c.set_source_rgb(*col); c.set_line_width(1.4 * k)
        c.move_to(cx, Y(hh)); c.line_to(cx, Y(ll)); c.stroke()
        top, bot = Y(max(o, cl)), Y(min(o, cl))
        c.rectangle(cx - bw * 0.32, top, bw * 0.64, max(bot - top, 1.5 * k)); c.fill()

def draw(path, W, H, t, social=False):
    th = THEMES[t]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(*th["bg"]); c.paint()
    c.set_source_rgb(*th["dot"])
    for gx in range(20, W, 28):
        for gy in range(20, H, 28):
            c.arc(gx, gy, 1.2, 0, 2 * math.pi); c.fill()
    k = H / 560
    L = 80 * k
    pill = f"AWESOME LIST  ·  LINKS CHECKED {CHECKED}"
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(15 * k)
    pw = c.text_extents(pill)[4] + 36 * k
    logo(c, L, 66 * k, 44 * k, th["ink"])
    L2 = L + 58 * k
    rrect(c, L2, 70 * k, pw, 36 * k, 18 * k); c.set_source_rgba(*ORANGE, 0.14); c.fill()
    text(c, pill, L2 + 18 * k, 93 * k, 15 * k, ORANGE, weight=cairo.FONT_WEIGHT_BOLD)
    x = L
    x += text(c, "Awesome ", x, 190 * k, 74 * k, th["ink"], "Inter Display", cairo.FONT_WEIGHT_BOLD)
    text(c, "GPT-6.3", x, 190 * k, 74 * k, ORANGE, "Inter Display", cairo.FONT_WEIGHT_BOLD)
    text(c, "Astra Trading", L, 272 * k, 74 * k, th["ink"], "Inter Display", cairo.FONT_WEIGHT_BOLD)
    text(c, "Skills, prompts, MCP servers, agents and free tools", L, 322 * k, 24 * k, th["sub"])
    text(c, "to trade smarter with OpenAI's GPT-6.3 Astra. Paper first.", L, 354 * k, 24 * k, th["sub"])
    x = L
    for big, small in [(str(N_SKILLS), "skills"), (str(N_PROMPTS), "prompts"), (f"{N_MCP:,}", "MCP servers"), (f"{N_TOOLS:,}", "free tools")]:
        c.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30 * k)
        bw = c.text_extents(big)[4]
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(15 * k)
        sw = c.text_extents(small)[4]
        w = max(bw, sw) + 36 * k
        rrect(c, x, 392 * k, w, 82 * k, 14 * k); c.set_source_rgb(*th["card"]); c.fill_preserve()
        c.set_source_rgb(*th["line"]); c.set_line_width(1.2); c.stroke()
        text(c, big, x + 18 * k, 432 * k, 30 * k, ORANGE, "Inter Display", cairo.FONT_WEIGHT_BOLD)
        text(c, small, x + 18 * k, 458 * k, 15 * k, th["sub"])
        x += w + 14 * k
    text(c, "github.com/RitOnchain/awesome-gpt-6.3-astra-trading   ·   @RitOnchain", L, 520 * k, 15 * k, th["sub"])

    R = W - 80 * k
    tw, thh = 560 * k, 300 * k
    tx, ty = R - tw, 150 * k
    # chart card behind the terminal
    c.save(); c.translate(tx + tw / 2 + 60 * k, ty + thh / 2 - 74 * k); c.rotate(-0.06)
    rrect(c, -tw / 2, -thh / 2, tw, thh, 18 * k); c.set_source_rgb(*th["card"]); c.fill_preserve()
    c.set_source_rgb(*th["line"]); c.set_line_width(1.4); c.stroke()
    text(c, "NVDA · 4H", -tw / 2 + 26 * k, -thh / 2 + 40 * k, 16 * k, ORANGE, weight=cairo.FONT_WEIGHT_BOLD)
    candles(c, -tw / 2 + 140 * k, -thh / 2 + 18 * k, tw - 170 * k, 70 * k, k, th)
    c.restore()
    rrect(c, tx, ty, tw, thh, 18 * k); c.set_source_rgb(*th["term"]); c.fill()
    for i, col in enumerate([(0.93, 0.42, 0.37), (0.96, 0.75, 0.31), (0.38, 0.78, 0.45)]):
        c.arc(tx + (28 + i * 22) * k, ty + 26 * k, 6.5 * k, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    logo(c, tx + tw - 50 * k, ty + 12 * k, 28 * k, th["termtxt"], 0.9)
    mono = "DejaVu Sans Mono"; fs = 16.5 * k; yy = ty + 70 * k; lx = tx + 28 * k
    grey, str_ = (0.6, 0.62, 0.61), (0.55, 0.80, 0.62)
    lines = [
        [("client.responses.create(", th["termtxt"])],
        [("  model=", th["termtxt"]), ('"gpt-6.3-astra"', str_), (",", th["termtxt"])],
        [("  reasoning={", th["termtxt"]), ('"effort"', str_), (": ", th["termtxt"]), ('"high"', str_), ("},", th["termtxt"])],
        [("  input=", th["termtxt"]), ('"Plan a trade on NVDA 4h"', str_), (")", th["termtxt"])],
        [("", th["termtxt"])],
        [("✓ ", (0.38, 0.78, 0.45)), ("signal ", th["termtxt"]), ("long · stop 2.1 ATR · 1.5R", grey)],
        [("✓ ", (0.38, 0.78, 0.45)), ("risk.py ", th["termtxt"]), ("ok · ", grey), ("PAPER", ORANGE), (" · awaiting you", grey)],
    ]
    for ln in lines:
        x = lx
        for seg, col in ln:
            x += text(c, seg, x, yy, fs, col, mono)
        yy += 31 * k
    s.write_to_png(str(path))

def social(path, t="light"):
    """1280x640 social card: the full banner, scaled to fit, centred on the same background."""
    import tempfile
    tmp = pathlib.Path(tempfile.mkdtemp()) / "b.png"
    draw(tmp, 1600, 560, t)
    W, H = 1280, 640
    src = cairo.ImageSurface.create_from_png(str(tmp))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(*THEMES[t]["bg"]); c.paint()
    k = W / 1600
    top = (H - 560 * k) / 2
    c.set_source_rgb(*THEMES[t]["dot"])           # continue the banner's dot grid above and below it
    for gx in range(20, 1600, 28):
        for gy in range(-560, 1120, 28):
            y = top + (20 + gy) * k
            if (y < top or y > top + 560 * k) and 0 <= y <= H:
                c.arc(gx * k, y, 1.2 * k, 0, 2 * math.pi); c.fill()
    c.translate(0, top); c.scale(k, k)
    c.set_source_surface(src, 0, 0); c.paint()
    s.write_to_png(str(path))

def button(path):
    """'Open in ChatGPT' button used on every prompt (drawn at 2x, shown at height 34)."""
    k = 2
    c0 = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 1, 1))
    c0.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c0.set_font_size(15 * k)
    tw_ = c0.text_extents("Open in ChatGPT")[4]
    W, H = int(tw_ + 62 * k), 34 * k
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    rrect(c, 0, 0, W, H, 8 * k); c.set_source_rgb(*ORANGE); c.fill()
    logo(c, 14 * k, 7 * k, 20 * k, (1, 1, 1))
    text(c, "Open in ChatGPT", 44 * k, 22.5 * k, 15 * k, (1, 1, 1), weight=cairo.FONT_WEIGHT_BOLD)
    s.write_to_png(str(path))

if __name__ == "__main__":
    out = ROOT / "assets"; out.mkdir(exist_ok=True)
    draw(out / "banner-light.png", 1600, 560, "light")
    draw(out / "banner-dark.png", 1600, 560, "dark")
    social(out / "social-preview.png")
    button(out / "brand/open-in-chatgpt.png")
    print("wrote assets/banner-light.png, banner-dark.png, social-preview.png")
