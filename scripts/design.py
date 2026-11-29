"""Shared design tokens, contrast guards, and SVG primitives for the profile README.

Every panel is generated in matched `dark` and `light` themes so the README
renders natively on both GitHub Dark (#0d1117) and GitHub Light (#ffffff)
via HTML <picture> media queries.

Palette & geometry reflect Youssef Yousry's live portfolio
(youssefyousry.techverse.site): disciplined monochrome neutrals, crisp 1px
hairlines, tight architectural radii (6-12px), and one engineering blue accent.
"""
from __future__ import annotations

from html import escape

# Canonical panel width matching GitHub's ~830-900px README column at 1:1 scale.
W = 900

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "canvas": "#0d1117",       # GitHub Dark README background
        "surface": "#111419",      # Primary framed card surface
        "surface2": "#161b22",     # Subtle interactive / chip surface
        "border": "#262c36",       # Crisp 1px architectural hairline
        "border_strong": "#384150",
        "rule": "#21262d",         # Open-section structural divider
        "ink": "#f0f3f6",          # Primary text (16.4:1 on surface)
        "ink2": "#9da5b4",         # Secondary body text (7.4:1 on surface)
        "ink3": "#7b8494",         # Tertiary metadata (4.8:1 on surface)
        "accent": "#4d9fff",       # Engineering blue text accent (7.1:1 on surface)
        "accent_fill": "#0066e6",  # Primary CTA button fill (5.3:1 with #fff)
        "accent_ink": "#ffffff",   # Ink on accent_fill
        "accent_soft": "#12233d",  # Subtle tinted tag surface
        "accent_border": "#1e3a63",
        "status": "#22c55e",       # Live availability indicator only
        "heat0": "#161b22",
        "heat1": "#11294a",
        "heat2": "#164684",
        "heat3": "#1d6ad0",
        "heat4": "#4d9fff",
        "lang0": "#4d9fff",
        "lang1": "#2563eb",
        "lang2": "#86c0ff",
        "lang3": "#607d9e",
        "lang4": "#94a3b8",
        "lang5": "#6b778c",
        "lang6": "#4b5565",
    },
    "light": {
        "canvas": "#ffffff",       # GitHub Light README background
        "surface": "#f8f9fb",      # Primary framed card surface
        "surface2": "#ffffff",     # Crisp chip / secondary button surface
        "border": "#dfe3ea",       # Crisp 1px architectural hairline
        "border_strong": "#c2cad6",
        "rule": "#e5e8ee",         # Open-section structural divider
        "ink": "#111318",          # Primary text (17.7:1 on surface)
        "ink2": "#475161",         # Secondary body text (7.5:1 on surface)
        "ink3": "#5f6b7d",         # Tertiary metadata (5.0:1 on surface)
        "accent": "#005fd9",       # Engineering blue text accent (5.5:1 on surface)
        "accent_fill": "#005fd9",  # Primary CTA button fill (5.8:1 with #fff)
        "accent_ink": "#ffffff",   # Ink on accent_fill
        "accent_soft": "#edf4ff",  # Subtle tinted tag surface
        "accent_border": "#c5dcff",
        "status": "#16a34a",       # Live availability indicator only
        "heat0": "#ebedf2",
        "heat1": "#c6dffe",
        "heat2": "#78b5fb",
        "heat3": "#2573e8",
        "heat4": "#0050bd",
        "lang0": "#005fd9",
        "lang1": "#2b7fff",
        "lang2": "#6aa8ff",
        "lang3": "#475569",
        "lang4": "#64748b",
        "lang5": "#8291a5",
        "lang6": "#b5c0ce",
    },
}

# Pure native system font stacks: GitHub <img>-embedded SVGs block remote web fonts.
SANS = (
    "-apple-system,BlinkMacSystemFont,'Segoe UI Variable Display','Segoe UI',"
    "'Helvetica Neue',Arial,sans-serif"
)
MONO = (
    "ui-monospace,'SF Mono','Cascadia Code','JetBrains Mono',SFMono-Regular,"
    "Menlo,Consolas,'Liberation Mono',monospace"
)

SANS_W = 0.54
MONO_W = 0.60

BASE_CSS = f"""
.sans{{font-family:{SANS}}}
.mono{{font-family:{MONO}}}
.num{{font-family:{SANS};font-variant-numeric:tabular-nums}}
"""


def esc(text: str) -> str:
    return escape(text, quote=True)


def _srgb_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = _srgb_luminance(fg), _srgb_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def verify_theme_contrast() -> None:
    """Assert WCAG AA contrast (>= 4.5:1) for all text/surface pairs."""
    for name, t in THEMES.items():
        checks = [
            ("ink/surface", t["ink"], t["surface"], 7.0),
            ("ink2/surface", t["ink2"], t["surface"], 4.5),
            ("ink3/surface", t["ink3"], t["surface"], 4.5),
            ("accent/surface", t["accent"], t["surface"], 4.5),
            ("ink/canvas", t["ink"], t["canvas"], 7.0),
            ("ink2/canvas", t["ink2"], t["canvas"], 4.5),
            ("ink3/canvas", t["ink3"], t["canvas"], 4.5),
            ("accent/canvas", t["accent"], t["canvas"], 4.5),
            ("accent_ink/accent_fill", t["accent_ink"], t["accent_fill"], 4.5),
            ("accent/accent_soft", t["accent"], t["accent_soft"], 4.5),
        ]
        for label, fg, bg, floor in checks:
            ratio = contrast_ratio(fg, bg)
            if ratio < floor:
                raise ValueError(f"[{name}] {label} contrast {ratio:.2f}:1 < {floor:.1f}:1")


def svg(w: int, h: int, body: str, *, title: str, css: str = "", defs: str = "") -> str:
    """Wrap body markup in a clean, accessible SVG document."""
    defs_block = f"<defs>{defs}</defs>\n" if defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{esc(title)}">\n'
        f"<title>{esc(title)}</title>\n"
        f"<style>{BASE_CSS}{css}</style>\n"
        f"{defs_block}{body}\n</svg>\n"
    )


def surface_frame(
    w: int,
    h: int,
    t: dict[str, str],
    *,
    x: float = 0.0,
    y: float = 0.0,
    rx: int = 12,
    fill_key: str = "surface",
) -> str:
    """Single-level architectural surface with a crisp 1px hairline border."""
    return (
        f'<rect x="{x + 0.5:g}" y="{y + 0.5:g}" width="{w - 1}" height="{h - 1}" rx="{rx}" '
        f'fill="{t[fill_key]}" stroke="{t["border"]}"/>'
    )


def est_width(text: str, size: float, *, mono: bool = False, tracking: float = 0.0) -> float:
    """Estimate rendered text width with narrow/wide glyph compensation."""
    if mono:
        return len(text) * (size * MONO_W + tracking)
    narrow = set("ilIjtfr1.,:;!|()[]/ ")
    wide = set("mwMW@%&QG")
    units = 0.0
    for ch in text:
        if ch in narrow:
            units += 0.34
        elif ch in wide:
            units += 0.78
        elif ch.isupper():
            units += 0.63
        else:
            units += SANS_W
    return units * size + max(len(text) - 1, 0) * tracking


def chip(
    x: float,
    y: float,
    label: str,
    t: dict[str, str],
    *,
    accent: bool = False,
    mono: bool = False,
    size: float = 11.0,
    h: float = 24.0,
    pad: float = 9.0,
) -> tuple[str, float]:
    """Compact architectural tag with 6px radius (no bubbly pills)."""
    tw = est_width(label, size, mono=mono)
    w = round(tw + pad * 2, 1)
    fill = t["accent_soft"] if accent else t["surface2"]
    stroke = t["accent_border"] if accent else t["border"]
    ink = t["accent"] if accent else t["ink2"]
    cls = "mono" if mono else "sans"
    out = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" '
        f'fill="{fill}" stroke="{stroke}"/>'
        f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + size * 0.35:.1f}" '
        f'text-anchor="middle" class="{cls}" font-size="{size}" font-weight="500" '
        f'fill="{ink}">{esc(label)}</text>'
    )
    return out, w


def arrow_ne(x: float, y: float, color: str, size: float = 12.0) -> str:
    """Crisp geometric north-east external link icon (replaces Unicode arrows)."""
    scale = size / 12.0
    return (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.3f})" '
        f'stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="M3.5 8.5 8.5 3.5"/><path d="M4.2 3.5h4.3v4.3"/></g>'
    )


verify_theme_contrast()
