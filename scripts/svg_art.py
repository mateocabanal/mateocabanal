"""Small, deterministic SVG primitives using the profile's real font outlines."""
from html import escape
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[1]
FONT = TTFont(ROOT / "fonts" / "JetBrainsMonoNerdFont-Regular.ttf")
CMAP = FONT.getBestCmap()
GLYPHS = FONT.getGlyphSet()
METRICS = FONT["hmtx"].metrics
UPM = FONT["head"].unitsPerEm
PALETTES = {
    "dark": dict(bg="#191724", panel="#1f1d2e", fg="#e0def4", muted="#aaa6c1",
                 line="#403d52", iris="#c4a7e7", foam="#9ccfd8", rose="#ebbcba",
                 gold="#f6c177", love="#eb6f92"),
    "light": dict(bg="#faf4ed", panel="#fffaf3", fg="#575279", muted="#797593",
                  line="#dfdad9", iris="#907aa9", foam="#286983", rose="#b4637a",
                  gold="#b98632", love="#b4637a"),
}

def number(value):
    return f"{value:.4f}".rstrip("0").rstrip(".")

def text_width(value, size, tracking=0):
    return sum(METRICS[CMAP[ord(c)]][0] for c in value) * size / UPM + max(0, len(value)-1) * tracking

def fit_text(value, size, max_width):
    """Truncate display labels only; complete names remain in alt text and links."""
    if text_width(value, size) <= max_width:
        return value
    while value and text_width(value + "...", size) > max_width:
        value = value[:-1]
    return value + "..."

class Canvas:
    def __init__(self, width, height, theme, title, description):
        self.width, self.height = width, height
        self.p = PALETTES[theme]
        self.title, self.description = title, description
        self.body, self.extra_defs, self.chars = [], [], set()

    def color(self, value):
        return self.p.get(value, value)

    def rect(self, x, y, width, height, fill, radius=0, stroke=None, opacity=1, fill_opacity=None):
        line = f' stroke="{self.color(stroke)}"' if stroke else ""
        fill_alpha = f' fill-opacity="{number(fill_opacity)}"' if fill_opacity is not None else ""
        self.body.append(f'<rect x="{number(x)}" y="{number(y)}" width="{number(width)}" height="{number(height)}" rx="{number(radius)}" fill="{self.color(fill)}"{fill_alpha} opacity="{number(opacity)}"{line}/>')

    def path(self, data, stroke, width=1, opacity=1):
        self.body.append(f'<path d="{data}" fill="none" stroke="{self.color(stroke)}" stroke-width="{number(width)}" opacity="{number(opacity)}"/>')

    def text(self, value, x, y, size, color="fg", tracking=0, label=None):
        missing = [c for c in value if ord(c) not in CMAP]
        if missing:
            raise ValueError(f"Unsupported glyphs: {missing!r}")
        length = text_width(value, size, tracking)
        if x < 0 or x + length > self.width - 12 or y > self.height - 4:
            raise ValueError(f"Text outside {self.width}x{self.height}: {value!r} at {x},{y}, width {length}")
        uses, cursor = [], 0
        for char in value:
            self.chars.add(char)
            if char != " ":
                uses.append(f'<use href="#g{ord(char):x}" x="{number(cursor)}"/>')
            cursor += METRICS[CMAP[ord(char)]][0] + tracking * UPM / size
        scale = size / UPM
        self.body.append(f'<g aria-label="{escape(label or value, quote=True)}" fill="{self.color(color)}" transform="translate({number(x)} {number(y)}) scale({number(scale)} {number(-scale)})">' + "".join(uses) + '</g>')

    def frame(self, fill_opacity=None):
        self.rect(.5, .5, self.width-1, self.height-1, "panel", radius=12, stroke="line", fill_opacity=fill_opacity)

    def finish(self):
        definitions = []
        for char in sorted(self.chars):
            if char == " ":
                continue
            pen = SVGPathPen(GLYPHS)
            GLYPHS[CMAP[ord(char)]].draw(pen)
            definitions.append(f'<path id="g{ord(char):x}" d="{pen.getCommands()}"/>')
        return "\n".join([
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(self.title)}</title>',
            f'<desc id="desc">{escape(self.description)}</desc>',
            '<metadata>JetBrainsMono Nerd Font Regular outlines. Font and icon notices are included in fonts/.</metadata>',
            '<defs>', *definitions, *self.extra_defs, '</defs>', *self.body, '</svg>', ''
        ])
