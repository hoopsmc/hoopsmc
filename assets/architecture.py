#!/usr/bin/env python3
"""Draws the four architecture SVGs next to this file.

    python architecture.py

Needs fontTools, Node.js (only to unpack the brotli stream of a .woff2 source) and an Inter
variable font: set INTER_FONT, or install Blender, which ships datafiles/fonts/Inter.woff2.
Inter is licensed under the SIL Open Font License 1.1. A Basic Latin subset is embedded.
Texts must stay in Basic Latin. The script stops when a text does not fit its box.
"""
import base64
import glob
import io
import os
import subprocess
import sys
import types
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))


def _unbrotli(data):
    js = "process.stdout.write(require('zlib').brotliDecompressSync(require('fs').readFileSync(0)))"
    return subprocess.run(["node", "-e", js], input=data, capture_output=True, check=True).stdout


class _Decompressor:
    def process(self, data, output_buffer_limit=None):
        return _unbrotli(data)

    def is_finished(self):
        return True


try:
    import brotli  # noqa: F401
except ImportError:
    sys.modules["brotli"] = types.SimpleNamespace(Decompressor=_Decompressor, error=Exception)

from fontTools import subset  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402
from fontTools.varLib import instancer  # noqa: E402

# ---------------------------------------------------------------- font
CHARS = "".join(chr(c) for c in range(32, 127))


def find_inter():
    if os.environ.get("INTER_FONT"):
        return os.environ["INTER_FONT"]
    hits = sorted(glob.glob("C:/Program Files/Blender Foundation/*/*/datafiles/fonts/Inter.woff2")
                  + glob.glob("/Applications/Blender.app/Contents/Resources/*/datafiles/fonts/Inter.woff2")
                  + glob.glob("/usr/share/blender/*/datafiles/fonts/Inter.woff2"))
    if not hits:
        sys.exit("Inter not found. Set INTER_FONT to an Inter variable font.")
    return hits[-1]


def load_font(weight):
    font = TTFont(find_inter(), recalcTimestamp=False)
    limits = {a.axisTag: (weight if a.axisTag == "wght" else a.defaultValue) for a in font["fvar"].axes}
    font = instancer.instantiateVariableFont(font, limits)
    font.flavor = None
    buf = io.BytesIO()
    font.save(buf)
    buf.seek(0)
    font = TTFont(buf, recalcTimestamp=False)
    options = subset.Options()
    options.layout_features = ["kern"]
    options.name_IDs = [0, 1, 2, 13, 14]
    options.hinting = False
    options.drop_tables += ["DSIG", "STAT", "meta"]
    worker = subset.Subsetter(options)
    worker.populate(text=CHARS)
    worker.subset(font)
    cmap, hmtx, upm = font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm
    widths = {ch: hmtx[cmap[ord(ch)]][0] / upm for ch in CHARS}
    font.flavor = "woff"
    out = io.BytesIO()
    font.save(out)
    return widths, base64.b64encode(out.getvalue()).decode()


FONTS = {w: load_font(w) for w in (400, 600)}


def width(text, size, weight):
    return sum(FONTS[weight][0][c] for c in text) * size


def wrap(text, size, weight, limit):
    lines = []
    for part in text.split("\n"):
        line = ""
        for word in part.split(" "):
            trial = (line + " " + word).strip()
            if width(trial, size, weight) <= limit:
                line = trial
            else:
                if not line:
                    raise SystemExit(f"Word too wide: {word}")
                lines.append(line)
                line = word
        lines.append(line)
    return lines


# ---------------------------------------------------------------- palettes
DARK = dict(
    bg="#070a16", bg_line="#242c52", card="#12172f", card_top="#171d3b", line="#2b3461", line_hi="#4a569a",
    inner="#0c1024", inner_line="#2b3461", chip="#1b2244", text="#f4f6ff", muted="#a9b2d2",
    offline="#a98bff", offline_fill="#141132", offline_line="#5b479f",
    live="#48d39a", live_fill="#0a1b22", live_line="#23705a", wire="#8791b3",
)
LIGHT = dict(
    bg="#f4f5fc", bg_line="#dce0f1", card="#ffffff", card_top="#ffffff", line="#d3d8ee", line_hi="#99a3d4",
    inner="#f5f6fd", inner_line="#d9ddf1", chip="#eceefa", text="#11163a", muted="#47507a",
    offline="#6236d9", offline_fill="#f0ecfd", offline_line="#b6a2f2",
    live="#08704c", live_fill="#e8f6f0", live_line="#8fcdb5", wire="#646d95",
)


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, pal):
        self.w, self.p, self.body = w, pal, []

    def add(self, s):
        self.body.append(s)

    def text(self, x, y, s, size=16, weight=400, color="text", anchor="start", limit=None):
        wide = width(s, size, weight)
        left = x - {"start": 0, "middle": wide / 2, "end": wide}[anchor]
        if left < 6 or left + wide > self.w - 6 or (limit and wide > limit):
            raise SystemExit(f"Text does not fit: {s} ({wide:.0f} px)")
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        b = ' class="b"' if weight == 600 else ""
        self.add(f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{self.p[color]}"{a}{b}>{escape(s)}</text>')

    def rect(self, x, y, w, h, fill, stroke, r=14, sw=1.25, dash=False):
        d = ' stroke-dasharray="5 5"' if dash else ""
        f = fill if fill.startswith("url") else self.p[fill]
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" '
                 f'stroke="{self.p[stroke]}" stroke-width="{sw}"{d}/>')

    def flow(self, x, y, w, items, center=False):
        """Stacks wrapped paragraphs from y. items: (text, size, weight, color, space_before). Returns the end."""
        for s, size, weight, color, before in items:
            y += before
            for line in wrap(s, size, weight, w):
                lead = round(size * 1.42)
                self.text(x + w / 2 if center else x, y + lead * 0.5 + size * 0.36, line, size, weight, color,
                          "middle" if center else "start", w)
                y += lead
        return y

    def card(self, x, y, w, h, items, stroke="line", pad=18, center=False, dash=False, extra=None):
        self.rect(x, y, w, h, "url(#card)", stroke, dash=dash)
        end = self.flow(x + pad, y + pad - 3, w - 2 * pad, items, center)
        if extra:
            end = extra(end)
        if end > y + h - 8:
            raise SystemExit(f"Card too low: {items[0][0]} needs {end - y + 8:.0f}, has {h}")
        return end

    def chips(self, x, y, w, words, size):
        cx, cy, h = x, y, size + 13
        for word in words:
            cw = width(word, size, 400) + 18
            if cx + cw > x + w + 0.5:
                cx, cy = x, cy + h + 6
            self.rect(cx, cy, cw, h, "chip", "inner_line", r=7, sw=1)
            self.text(cx + 9, cy + h / 2 + size * 0.36, word, size)
            cx += cw + 6
        return cy + h

    def arrow(self, points, color, both=False, dash=False, r=14):
        """Orthogonal polyline with rounded corners and solid heads."""
        col = self.p[color]
        pts = [tuple(map(float, q)) for q in points]

        def toward(a, b, dist):
            dx, dy = b[0] - a[0], b[1] - a[1]
            n = (dx * dx + dy * dy) ** 0.5
            return (a[0] + dx / n * dist, a[1] + dy / n * dist)

        heads = [(pts[-1], pts[-2])] + ([(pts[0], pts[1])] if both else [])
        line = pts[:]
        line[-1] = toward(pts[-1], pts[-2], 7)
        if both:
            line[0] = toward(pts[0], pts[1], 7)
        d = f"M{line[0][0]:g} {line[0][1]:g}"
        for i in range(1, len(line) - 1):
            a, b = toward(line[i], line[i - 1], r), toward(line[i], line[i + 1], r)
            d += f"L{a[0]:g} {a[1]:g}Q{line[i][0]:g} {line[i][1]:g} {b[0]:g} {b[1]:g}"
        d += f"L{line[-1][0]:g} {line[-1][1]:g}"
        dd = ' stroke-dasharray="5 5"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"{dd}/>')
        for tip, prev in heads:
            base = toward(tip, prev, 10)
            ux, uy = (tip[0] - base[0]) / 10, (tip[1] - base[1]) / 10
            self.add(f'<path d="M{tip[0]:g} {tip[1]:g}L{base[0] - uy * 5.5:g} {base[1] + ux * 5.5:g}'
                     f'L{base[0] + uy * 5.5:g} {base[1] - ux * 5.5:g}Z" fill="{col}"/>')

    def svg(self, h):
        p = self.p
        faces = "".join(
            f"@font-face{{font-family:'I';font-weight:{w};src:url(data:font/woff;base64,{FONTS[w][1]}) format('woff')}}"
            for w in FONTS)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h}" width="{self.w}" height="{h}" '
            f'role="img" aria-labelledby="t d">\n'
            f'<title id="t">{escape(TITLE)}</title>\n<desc id="d">{escape(DESC)}</desc>\n'
            f'<!-- Embedded font: subset of Inter, The Inter Project Authors, SIL Open Font License 1.1 -->\n'
            f"<style>{faces}text{{font-family:'I',Inter,system-ui,'Segoe UI',sans-serif;font-weight:400}}"
            f".b{{font-weight:600}}</style>\n"
            f'<defs><linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["card_top"]}"/>'
            f'<stop offset="1" stop-color="{p["card"]}"/></linearGradient></defs>\n'
            f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{h - 1}" rx="18" fill="{p["bg"]}" stroke="{p["bg_line"]}"/>\n'
            + "\n".join(self.body) + "\n</svg>\n")


# ---------------------------------------------------------------- content
TITLE = "How an AI coding agent builds and tests a Hearts of Iron IV mod"
DESC = ("A person describes a mod to a coding agent (Codex, Claude Code, Cursor or another MCP client). "
        "The agent follows the kit Agentic HOI4 Modding in the mod folder, a Git repository. "
        "Offline loop: the agent uses HOI4 Agent Tools to check and render the mod files from source, "
        "in seconds, without starting the game. Content tools add icons, flags, event art, leader portraits "
        "and 3D units to the folder. Live loop: the game Hearts of Iron IV loads the mod, HOI4 Live Tools "
        "starts and plays it and returns a report with evidence to the agent. HOI4 Script Extender adds "
        "abilities inside the game that its own script does not have. The desktop app HOI4 Agentic Setup installs "
        "the kit and registers the MCP servers with the agent.")

PERSON = ("Modder", "describes a mod, plays the result")
AGENT = ("Coding agent", "Codex, Claude Code, Cursor or another MCP client")
MCP = "MCP server"
AGENT_TOOLS = ("HOI4 Agent Tools", "Indexes, validates, edits and renders maps, focus trees, windows and events from source.")
MOD = ("Mod folder in Git", ["script", "map", "interface", "art", "3D models"])
KIT = ("Agentic HOI4 Modding", "The kit. Instructs the agent.", "42 skills, 24 specialist agents, file checks, offline wiki")
CONTENT = [("HOI4 Imagegen (MCP)", "Icons, portraits, flags, event art, interface art"),
           ("HOI4 ComfyUI Portrait Workflow", "Photo or text to painted leader portrait"),
           ("HOI4 Blender Tools", "3D models and animations: edit, check, export")]
GAME = ("Hearts of Iron IV", "The running game loads the mod. This is the real test.")
EXTENDER = ("HOI4 Script Extender", "Abilities the game's own script does not have")
LIVE = ("HOI4 Live Tools", "Starts the game, reads its state, acts with player input, "
        "collects error.log and screenshots, returns a report with evidence.")
SETUP = ("HOI4 Agentic Setup", "Desktop app (Rust, Tauri). Installs the kit into the mod folder and "
         "registers the MCP servers with the agent.")


def desktop(pal):
    c = Canvas(1000, pal)
    left, mid, right, wl, wm = 24, 364, 688, 288, 272

    # loop wiring first, cards sit on top
    c.arrow([(500, 96), (500, 136)], "wire", both=True)
    c.arrow([(mid, 190), (48, 190), (48, 328)], "offline", both=True)
    c.arrow([(left + wl, 408), (mid, 408)], "offline", both=True)
    c.arrow([(500, 240), (500, 328)], "live")
    c.text(514, 290, "edits files", color="muted")
    c.arrow([(500, 666), (500, 716)], "live")
    c.text(514, 697, "loads the mod", color="muted")
    c.arrow([(mid + wm, 806), (952, 806), (952, 524)], "live", both=True)
    c.text(794, 794, "state and input", color="muted", anchor="middle")
    c.arrow([(952, 328), (952, 190), (mid + wm, 190)], "live")
    c.arrow([(right, 640), (mid + wm, 640)], "wire", dash=True)
    c.arrow([(left + wl, 640), (mid, 640)], "wire")

    # loop labels inside each loop
    c.text(72, 232, "Offline loop:", 21, 600, "offline")
    c.text(72, 262, "check and render from source", 17, 600)
    c.text(72, 288, "Seconds, no game started", color="muted")
    c.text(928, 232, "Live loop:", 21, 600, "live", "end")
    c.text(928, 262, "play and observe", 17, 600, anchor="end")
    c.text(928, 288, "The report returns to the agent", color="muted", anchor="end")

    c.card(mid, 28, wm, 68, [(PERSON[0], 20, 600, "text", 0), (PERSON[1], 16, 400, "muted", 0)], center=True, pad=8)
    c.card(mid, 136, wm, 104, [(AGENT[0], 21, 600, "text", 0), (AGENT[1], 16, 400, "muted", 2)],
           stroke="line_hi", center=True, pad=8)

    c.card(left, 328, wl, 196, [(MCP, 16, 600, "offline", 0), (AGENT_TOOLS[0], 21, 600, "text", 2),
                                (AGENT_TOOLS[1], 16, 400, "muted", 4)], stroke="offline_line")

    def mod_extra(end):
        end = c.chips(mid + 16, end + 10, wm - 32, MOD[1], 16)
        top, h = end + 18, 164
        c.rect(mid + 12, top, wm - 24, h, "inner", "inner_line", r=10)
        e = c.flow(mid + 26, top + 12, wm - 52, [(KIT[0], 18, 600, "text", 0), (KIT[1], 16, 400, "text", 4),
                                                (KIT[2], 16, 400, "muted", 10)])
        if e > top + h - 10:
            raise SystemExit(f"Kit box too low: {e - top + 10:.0f}")
        return top + h

    c.card(mid, 328, wm, 338, [(MOD[0], 21, 600, "text", 0)], stroke="line_hi", extra=mod_extra)

    items = [("Content tools", 16, 600, "muted", 0)]
    for name, what in CONTENT:
        items += [(name, 17, 600, "text", 14), (what, 16, 400, "muted", 1)]
    c.card(left, 548, wl, 334, items)

    c.card(right, 328, 288, 196, [(MCP, 16, 600, "live", 0), (LIVE[0], 21, 600, "text", 2),
                                  (LIVE[1], 16, 400, "muted", 4)], stroke="live_line")
    c.card(right, 548, 236, 196, [(SETUP[0], 17, 600, "text", 0), (SETUP[1], 16, 400, "muted", 4)], pad=16)

    def game_extra(end):
        top, h = end + 12, 90
        c.rect(mid + 12, top, wm - 24, h, "inner", "inner_line", r=10)
        e = c.flow(mid + 24, top + 9, wm - 44, [(EXTENDER[0], 17, 600, "text", 0), (EXTENDER[1], 16, 400, "muted", 1)])
        if e > top + h - 6:
            raise SystemExit(f"Extender box too low: {e - top + 6:.0f}")
        return top + h

    c.card(mid, 716, wm, 204, [(GAME[0], 21, 600, "text", 0), (GAME[1], 16, 400, "muted", 4)],
           stroke="live_line", pad=16, extra=game_extra)
    return c.svg(944)


def phone(pal):
    c = Canvas(390, pal)
    x, w, m = 28, 318, 187  # card column, its centre
    S, T = 15, 18

    def card(y, h, items, **kw):
        kw.setdefault("pad", 14)
        return c.card(x, y, w, h, items, **kw)

    card(16, 68, [(PERSON[0], T, 600, "text", 0), (PERSON[1], S, 400, "muted", 0)], center=True, pad=12)
    c.arrow([(m, 84), (m, 116)], "wire", both=True)
    card(116, 94, [(AGENT[0], T, 600, "text", 0), (AGENT[1], S, 400, "muted", 2)], stroke="line_hi", center=True)

    # offline loop panel
    c.rect(16, 244, 342, 242, "offline_fill", "offline_line", r=18)
    c.text(x + 2, 272, "Offline loop:", T, 600, "offline")
    c.text(x + 2, 295, "check and render from source", 16, 600)
    c.text(x + 2, 316, "Seconds, no game started", S, color="muted")
    card(330, 142, [(MCP, S, 600, "offline", 0), (AGENT_TOOLS[0], T, 600, "text", 0),
                    (AGENT_TOOLS[1], S, 400, "muted", 4)], stroke="offline_line")
    c.arrow([(m, 210), (m, 244)], "offline", both=True)
    c.arrow([(m, 486), (m, 520)], "offline", both=True)

    def mod_extra(end):
        end = c.chips(x + 14, end + 8, w - 28, MOD[1], S)
        top, h = end + 14, 112
        c.rect(x + 10, top, w - 20, h, "inner", "inner_line", r=10)
        e = c.flow(x + 22, top + 9, w - 44, [(KIT[0], 16, 600, "text", 0), (KIT[1], S, 400, "text", 2),
                                             (KIT[2], S, 400, "muted", 6)])
        if e > top + h - 8:
            raise SystemExit(f"Kit box too low: {e - top + 8:.0f}")
        return top + h

    card(520, 244, [(MOD[0], T, 600, "text", 0)], stroke="line_hi", extra=mod_extra)

    # live loop panel
    c.arrow([(m, 764), (m, 798)], "live")
    c.rect(16, 798, 342, 446, "live_fill", "live_line", r=18)
    c.text(x + 2, 826, "Live loop:", T, 600, "live")
    c.text(x + 2, 849, "play and observe", 16, 600)

    def game_extra(end):
        top, h = end + 10, 80
        c.rect(x + 10, top, w - 20, h, "inner", "inner_line", r=10)
        e = c.flow(x + 22, top + 7, w - 40, [(EXTENDER[0], 16, 600, "text", 0), (EXTENDER[1], S, 400, "muted", 0)])
        if e > top + h - 4:
            raise SystemExit(f"Extender box too low: {e - top + 4:.0f}")
        return top + h

    card(864, 180, [(GAME[0], T, 600, "text", 0), (GAME[1], S, 400, "muted", 2)], stroke="live_line",
         extra=game_extra)
    c.arrow([(m, 1044), (m, 1078)], "live", both=True)
    card(1078, 156, [(MCP, S, 600, "live", 0), (LIVE[0], T, 600, "text", 0), (LIVE[1], S, 400, "muted", 4)],
         stroke="live_line")
    # the report goes back up the right edge
    c.arrow([(x + w, 1154), (374, 1154), (374, 163), (x + w, 163)], "live", r=12)
    c.text(344, 826, "report to agent", S, color="live", anchor="end")

    # supporting tools
    items = [("Content tools for the mod folder", 16, 600, "text", 0)]
    for name, what in CONTENT:
        items += [(name, S, 600, "text", 10), (what, S, 400, "muted", 0)]
    c.card(16, 1268, 358, 224, items, pad=16)
    c.card(16, 1504, 358, 128, [(SETUP[0], 16, 600, "text", 0), (SETUP[1], S, 400, "muted", 4)], pad=16)
    return c.svg(1648)


if __name__ == "__main__":
    for name, draw, pal in (("architecture-dark", desktop, DARK), ("architecture-light", desktop, LIGHT),
                            ("architecture-phone-dark", phone, DARK), ("architecture-phone-light", phone, LIGHT)):
        path = os.path.join(HERE, name + ".svg")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(draw(pal))
        size = os.path.getsize(path)
        if size > 150_000:
            sys.exit(f"{name}: {size} bytes, over 150 KB")
        print(name, size)
