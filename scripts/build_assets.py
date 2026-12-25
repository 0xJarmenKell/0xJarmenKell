"""Build static dark & light SVG panels for the GitHub profile README.

    python scripts/build_assets.py

Outputs paired assets under assets/dark/ and assets/light/ using the shared
tokens in scripts/design.py. Zero external network fetches required.
Stats are generated separately by scripts/render_stats.py (refreshed daily
via .github/workflows/profile-stats.yml).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from design import (  # noqa: E402
    THEMES,
    W,
    arrow_ne,
    chip,
    esc,
    est_width,
    surface_frame,
    svg,
    verify_theme_contrast,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# ─────────────────────────────── CONTENT ────────────────────────────────

NAME = "Youssef Yousry Younis"
HANDLE = "@0xJarmenKell"
LOCATION = "Cairo, Egypt"
EMAIL = "youssefyousry994@gmail.com"
PORTFOLIO_URL = "https://youssefyousry.techverse.site/"
PORTFOLIO_HOST = "youssefyousry.techverse.site"
RESUME_URL = "https://youssefyousry.techverse.site/wp-content/uploads/2026/11/youssef-yousry-gcv.pdf?v=20261226c"

HERO_SPECS = [
    ("Focus", "ERP, CRM & Web Platforms"),
    ("Frontend", "Next.js, Angular, React"),
    ("Backend", "Node.js, PHP, PostgreSQL"),
    ("Systems", "Docker, AWS, Linux, eJPT"),
]

PRACTICE = [
    (
        "Engineering Leadership",
        "layers",
        [
            "Founder and CEO at Techverse, guiding",
            "system architecture, code quality, and",
            "end-to-end production delivery.",
        ],
    ),
    (
        "Full-Stack & Enterprise Web",
        "code",
        [
            "Shipping multi-module ERPs, bilingual",
            "Next.js and Angular apps, REST APIs,",
            "and custom WordPress commerce.",
        ],
    ),
    (
        "Infrastructure & Security",
        "shield",
        [
            "Grounded in Linux administration, CCNA",
            "networking, Docker and AWS pipelines,",
            "and web application security testing.",
        ],
    ),
]

# Ordered 1-10 per Youssef's top-tier production list.
# (slug, title, domain_label, url, lines, tags, is_live_app)
PROJECTS = [
    (
        "01-devhouse",
        "DevHouse International",
        "devhouse-int.com/ar",
        "https://devhouse-int.com/ar",
        [
            "Bilingual corporate platform for an enterprise software",
            "house delivering custom systems and business automation.",
        ],
        ["Next.js", "Bilingual AR/EN", "Enterprise"],
        False,
    ),
    (
        "02-mascharity",
        "Mass Charity System",
        "mascharity.com/ar",
        "https://mascharity.com/ar",
        [
            "Governance and operations showcase for Kuwaiti charities",
            "unifying donors, sponsorships, projects, and accounting.",
        ],
        ["Next.js", "Nonprofit", "Kuwait"],
        False,
    ),
    (
        "03-flexora-site",
        "FlexoraERP System Website",
        "site.flexora-erp.net",
        "https://site.flexora-erp.net/",
        [
            "Product showcase for an Arabic-native 16-module ERP",
            "suite built around a single unified posting engine.",
        ],
        ["Next.js", "ERP Product", "RTL Arabic"],
        False,
    ),
    (
        "04-flexora-app",
        "FlexoraERP System",
        "web.flexora-erp.net",
        "https://web.flexora-erp.net/",
        [
            "Live enterprise ERP web application powering RTL Arabic",
            "workflows across finance, inventory, and operations.",
        ],
        ["Web App", "Angular", "Enterprise ERP"],
        True,
    ),
    (
        "05-social-bang",
        "The Social Bang",
        "thesocialbang.com.au",
        "https://www.thesocialbang.com.au/",
        [
            "Custom agency website for a Sydney social media and",
            "branding studio serving businesses across Australia.",
        ],
        ["WordPress", "Agency", "Sydney, AU"],
        False,
    ),
    (
        "06-socialtap-nfc",
        "SocialTapNFC",
        "socialtapnfc.au",
        "https://www.socialtapnfc.au/",
        [
            "Australian e-commerce storefront for NFC business cards,",
            "Google review stands, and tap-to-view emergency cards.",
        ],
        ["WordPress", "E-Commerce", "Australia"],
        False,
    ),
    (
        "07-goodwill-lawyers",
        "Goodwill Lawyers",
        "goodwilllawyers.com.au",
        "https://goodwilllawyers.com.au/",
        [
            "Multi-state Australian legal practice website covering",
            "property conveyancing, family law, and partner visas.",
        ],
        ["WordPress", "Legal", "Australia"],
        False,
    ),
    (
        "08-mt-pritchard",
        "Mt Pritchard Automotive",
        "mtpritchardautomotive.dreamhosters.com",
        "https://mtpritchardautomotive.dreamhosters.com/",
        [
            "Service website for a 40-year Sydney workshop covering",
            "mechanical repairs, diagnostics, hybrid, and EV care.",
        ],
        ["WordPress", "Automotive", "Sydney, AU"],
        False,
    ),
    (
        "09-spec-properties",
        "Spec Properties",
        "spechomeproperties.com/en",
        "https://spechomeproperties.com/en",
        [
            "Luxury Dubai real estate brokerage platform featuring",
            "curated waterfront estates, custom APIs, and CRM sync.",
        ],
        ["Next.js", "Real Estate", "Dubai, UAE"],
        False,
    ),
    (
        "10-elie-landscaping",
        "Elie Landscaping",
        "elielandscaping.com.au",
        "https://www.elielandscaping.com.au/",
        [
            "Brand site for a Sydney and Sutherland Shire outdoor",
            "studio focused on garden design, turf, and irrigation.",
        ],
        ["WordPress", "Local Brand", "Sydney, AU"],
        False,
    ),
]

STACK = [
    ("Languages", ["TypeScript", "JavaScript", "PHP", "Python", "Go", "SQL", "Bash", "PowerShell"]),
    ("Frontend", ["Next.js", "React", "Angular", "Tailwind CSS", "Sass", "Redux", "Vite", "HTML5 / CSS3"]),
    ("Backend & Data", ["Node.js", "Express", "REST & GraphQL", "Prisma", "PostgreSQL", "MySQL", "MongoDB", "Supabase"]),
    ("CMS & Commerce", ["WordPress", "Custom Themes & Plugins", "Shopify", "Drupal"]),
    ("DevOps & Security", ["Docker", "AWS", "Linux (RHCSA)", "CI/CD", "Git", "CCNA", "Pentesting (eJPT)"]),
]

BUTTONS = [
    ("portfolio", "Visit Portfolio", "globe", True),
    ("resume", "Resume (PDF)", "doc", False),
    ("linkedin", "LinkedIn", "linkedin", False),
    ("email", "Email", "mail", False),
    ("blog", "Blog", "pen", False),
]

# ─────────────────────────────── ICONS ──────────────────────────────────

PRACTICE_ICONS = {
    "layers": (
        '<path d="M9 2.5 16 6.2 9 9.9 2 6.2Z"/>'
        '<path d="M2 9.8 9 13.5 16 9.8"/>'
        '<path d="M2 13.2 9 16.9 16 13.2"/>'
    ),
    "code": (
        '<path d="M6.2 5 2 9.5 6.2 14"/>'
        '<path d="M11.8 5 16 9.5 11.8 14"/>'
        '<path d="M10.4 3.5 7.6 15.5"/>'
    ),
    "shield": (
        '<path d="M9 2.2 15.2 4.8V9.5c0 3.7-2.6 6.3-6.2 7.5-3.6-1.2-6.2-3.8-6.2-7.5V4.8Z"/>'
        '<path d="M6.3 9.6 8.2 11.5 12 7.5"/>'
    ),
}

BTN_ICONS = {
    "globe": (
        '<circle cx="8" cy="8" r="6.2"/>'
        '<ellipse cx="8" cy="8" rx="2.7" ry="6.2"/>'
        '<path d="M1.8 8h12.4"/>'
    ),
    "doc": (
        '<path d="M3.5 1.8h5.7L12.8 5.4v8.2a1 1 0 0 1-1 1H3.5a1 1 0 0 1-1-1V2.8a1 1 0 0 1 1-1Z"/>'
        '<path d="M9.2 1.8v3.6h3.6"/><path d="M5.2 8.8h5.2M5.2 11.4h3.6"/>'
    ),
    "linkedin": (
        '<rect x="1.8" y="1.8" width="12.4" height="12.4" rx="2.4"/>'
        '<path d="M5.2 7v4.2"/><circle cx="5.2" cy="4.9" r=".7" fill="currentColor" stroke="none"/>'
        '<path d="M8 11.2V8.6a1.7 1.7 0 0 1 3.4 0v2.6"/>'
    ),
    "mail": (
        '<rect x="1.8" y="3.2" width="12.4" height="9.6" rx="1.6"/>'
        '<path d="m2.3 4.3 5.7 4.4 5.7-4.4"/>'
    ),
    "pen": (
        '<path d="M2.6 13.4 3.5 10l7.4-7.4 2.5 2.5L6 12.5Z"/>'
        '<path d="m9.4 4.1 2.5 2.5"/>'
    ),
}


def write(theme: str, rel: str, content: str) -> None:
    path = OUT / theme / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


# ───────────────────────────────── HERO ─────────────────────────────────

def build_hero(theme: str, t: dict[str, str]) -> None:
    w, h = W, 276
    split_x = 608
    dot_opacity = ".34" if theme == "dark" else ".46"
    dot_color = t["border_strong"]

    defs = f"""
<clipPath id="hero-clip"><rect width="{w}" height="{h}" rx="12"/></clipPath>
<pattern id="dot-grid" width="18" height="18" patternUnits="userSpaceOnUse">
  <circle cx="9" cy="9" r="1" fill="{dot_color}" opacity="{dot_opacity}"/>
</pattern>"""

    b = ['<g clip-path="url(#hero-clip)">']
    b.append(f'<rect width="{w}" height="{h}" fill="{t["surface"]}"/>')
    # Right architectural specification bay with subtle dot matrix
    b.append(f'<rect x="{split_x}" y="0" width="{w - split_x}" height="{h}" fill="{t["surface2"]}"/>')
    b.append(f'<rect x="{split_x}" y="0" width="{w - split_x}" height="{h}" fill="url(#dot-grid)"/>')
    b.append(f'<path d="M{split_x}.5 0V{h}" stroke="{t["border"]}"/>')

    # Left column: status -> identity -> dual role -> real positioning -> metadata
    b.append(f'<circle cx="42" cy="40" r="3.5" fill="{t["status"]}"/>')
    b.append(
        f'<text x="53" y="44" class="sans" font-size="12.5" font-weight="500" fill="{t["ink2"]}">'
        f'Available for consulting and senior engineering</text>'
    )

    b.append(
        f'<text x="38" y="96" class="sans" font-size="38" font-weight="700" '
        f'letter-spacing="-1.0" fill="{t["ink"]}">{esc(NAME)}</text>'
    )

    b.append(
        f'<text x="39" y="128" class="sans" font-size="15.5" font-weight="500" fill="{t["ink"]}">'
        f'Founder &amp; CEO at Techverse'
        f'<tspan fill="{t["border_strong"]}" dx="10">/</tspan>'
        f'<tspan fill="{t["ink2"]}" dx="10">Senior Full-Stack Engineer at DevHouse</tspan></text>'
    )

    b.append(
        f'<text x="39" y="168" class="sans" font-size="14" fill="{t["ink2"]}">'
        f'Architecting enterprise ERPs, bilingual web platforms, and custom e-commerce</text>'
    )
    b.append(
        f'<text x="39" y="190" class="sans" font-size="14" fill="{t["ink2"]}">'
        f'for teams across Egypt, the UAE, Kuwait, and Australia.</text>'
    )

    # Bottom metadata bar with optically symmetrical dividers
    b.append(f'<path d="M39 220H{split_x - 36}" stroke="{t["rule"]}"/>')
    meta_x = 39.0
    b.append(
        f'<text x="{meta_x:.1f}" y="245" class="mono" font-size="12" font-weight="500" fill="{t["accent"]}">'
        f'{esc(HANDLE)}</text>'
    )
    div1 = round(meta_x + est_width(HANDLE, 12, mono=True) + 14)
    b.append(f'<path d="M{div1}.5 234v13" stroke="{t["border_strong"]}"/>')
    loc_x = div1 + 14
    b.append(
        f'<text x="{loc_x}" y="245" class="sans" font-size="12.5" fill="{t["ink3"]}">'
        f'{esc(LOCATION)}</text>'
    )
    div2 = round(loc_x + est_width(LOCATION, 12.5) + 14)
    b.append(f'<path d="M{div2}.5 234v13" stroke="{t["border_strong"]}"/>')
    b.append(
        f'<text x="{div2 + 14}" y="245" class="sans" font-size="12.5" fill="{t["ink3"]}">'
        f'5+ years shipping production web &amp; security systems</text>'
    )

    # Right column: geometric 0x monogram + architectural key-value spec ledger
    rx0 = split_x + 28
    rx1 = w - 28
    b.append(
        f'<rect x="{rx0}" y="28" width="42" height="32" rx="6" fill="{t["surface"]}" '
        f'stroke="{t["border_strong"]}"/>'
        f'<text x="{rx0 + 21}" y="49" text-anchor="middle" class="mono" font-size="14" '
        f'font-weight="700" fill="{t["ink"]}">0x</text>'
    )
    b.append(
        f'<text x="{rx1}" y="48.5" text-anchor="end" class="mono" font-size="11" '
        f'fill="{t["ink3"]}">CAI / UTC+2</text>'
    )

    y = 92
    for i, (key, val) in enumerate(HERO_SPECS):
        if i > 0:
            b.append(f'<path d="M{rx0} {y - 18}.5H{rx1}" stroke="{t["rule"]}"/>')
        b.append(
            f'<text x="{rx0}" y="{y}" class="sans" font-size="11.5" font-weight="500" '
            f'fill="{t["ink3"]}">{esc(key)}</text>'
        )
        b.append(
            f'<text x="{rx1}" y="{y}" text-anchor="end" class="sans" font-size="12" '
            f'font-weight="500" fill="{t["ink"]}">{esc(val)}</text>'
        )
        y += 34

    # Direct portfolio link footer inside right column
    b.append(f'<path d="M{rx0} 220H{rx1}" stroke="{t["rule"]}"/>')
    b.append(
        f'<text x="{rx0}" y="245" class="mono" font-size="11.5" font-weight="500" '
        f'fill="{t["accent"]}">{esc(PORTFOLIO_HOST)}</text>'
    )
    b.append(arrow_ne(rx1 - 12, 235, t["accent"], 12))

    b.append("</g>")
    b.append(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="11.5" fill="none" stroke="{t["border"]}"/>')

    write(
        theme,
        "hero.svg",
        svg(
            w,
            h,
            "\n".join(b),
            defs=defs,
            title=f"{NAME} ({HANDLE}) — Founder & CEO at Techverse, Senior Full-Stack Engineer at DevHouse LTD.",
        ),
    )


# ───────────────────────────── ACTION BAR ───────────────────────────────

def build_buttons(theme: str, t: dict[str, str]) -> None:
    h = 38
    for slug, label, icon, primary in BUTTONS:
        tw = est_width(label, 13.5)
        extra_arrow = 15 if primary else 0
        w = int(round(15 + 16 + 9 + tw + extra_arrow + 15))

        fill = t["accent_fill"] if primary else t["surface"]
        stroke = t["accent_fill"] if primary else t["border"]
        fg = t["accent_ink"] if primary else t["ink"]
        ic = t["accent_ink"] if primary else t["ink2"]

        b = [
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="8" '
            f'fill="{fill}" stroke="{stroke}"/>',
            f'<g transform="translate(15 11)" stroke="{ic}" color="{ic}" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round">{BTN_ICONS[icon]}</g>',
            f'<text x="39" y="23.8" class="sans" font-size="13.5" '
            f'font-weight="{"600" if primary else "500"}" fill="{fg}">{esc(label)}</text>',
        ]
        if primary:
            b.append(arrow_ne(w - 25, 13, fg, 12))

        write(theme, f"buttons/{slug}.svg", svg(w, h, "\n".join(b), title=label))


# ────────────────────────────── PRACTICE ────────────────────────────────

def build_practice(theme: str, t: dict[str, str]) -> None:
    """Open 3-column architectural ledger on transparent canvas (no nested boxes)."""
    w, h = W, 152
    col_w = 276
    gap = 36

    b = [
        f'<path d="M0 .5H{w}" stroke="{t["rule"]}"/>',
        f'<path d="M0 {h - .5}H{w}" stroke="{t["rule"]}"/>',
    ]

    for i, (title, icon, lines) in enumerate(PRACTICE):
        x = i * (col_w + gap)
        if i > 0:
            div_x = x - gap / 2
            b.append(f'<path d="M{div_x:.1f} 24V{h - 24}" stroke="{t["rule"]}"/>')

        b.append(
            f'<g transform="translate({x} 27)" stroke="{t["accent"]}" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round">{PRACTICE_ICONS[icon]}</g>'
        )
        b.append(
            f'<text x="{x + 26}" y="40.5" class="sans" font-size="15" font-weight="600" '
            f'letter-spacing="-0.2" fill="{t["ink"]}">{esc(title)}</text>'
        )
        for j, ln in enumerate(lines):
            b.append(
                f'<text x="{x}" y="{69 + j * 21}" class="sans" font-size="13" '
                f'fill="{t["ink2"]}">{esc(ln)}</text>'
            )

    write(
        theme,
        "practice.svg",
        svg(
            w,
            h,
            "\n".join(b),
            title="Core areas: Engineering Leadership, Full-Stack & Enterprise Web, Infrastructure & Security",
        ),
    )


# ──────────────────────────── SELECTED WORK ─────────────────────────────

def build_work(theme: str, t: dict[str, str]) -> None:
    # Open editorial section header (no outer card, no eyebrow number)
    hw, hh = W, 56
    hb = [
        f'<text x="0" y="24" class="sans" font-size="22" font-weight="700" '
        f'letter-spacing="-0.4" fill="{t["ink"]}">Selected work</text>',
        f'<text x="0" y="46" class="sans" font-size="13.5" fill="{t["ink3"]}">'
        f'Production platforms and web applications shipped across MENA and Australia.</text>',
        f'<text x="{hw - 18}" y="23" text-anchor="end" class="sans" font-size="13" '
        f'font-weight="500" fill="{t["accent"]}">All repositories</text>',
        arrow_ne(hw - 13, 12.5, t["accent"], 12.5),
    ]
    write(
        theme,
        "work/header.svg",
        svg(hw, hh, "\n".join(hb), title="Selected work — browse all repositories"),
    )

    # 10 individual clickable cards with outer-flush Swiss grid geometry.
    # Each slot is 450px wide (450 * 2 = 900): left cards leave 7px right gutter,
    # right cards leave 7px left gutter -> exact 14px center gutter & flush edges.
    slot_w, card_w, card_h = 450, 443, 148
    for idx, (slug, title, domain, _url, lines, tags, is_app) in enumerate(PROJECTS):
        is_right = idx % 2 == 1
        is_last_row = idx >= len(PROJECTS) - 2
        slot_h = card_h if is_last_row else card_h + 10
        ox = 7.0 if is_right else 0.0

        b = [surface_frame(card_w, card_h, t, x=ox, y=0.0, rx=10)]

        # Title + external-link affordance
        b.append(
            f'<text x="{ox + 22:g}" y="33" class="sans" font-size="16" font-weight="600" '
            f'letter-spacing="-0.25" fill="{t["ink"]}">{esc(title)}</text>'
        )
        b.append(arrow_ne(ox + card_w - 31, 21, t["ink3"], 12.5))

        # Live domain in crisp mono
        b.append(
            f'<text x="{ox + 22:g}" y="53" class="mono" font-size="11.5" font-weight="500" '
            f'fill="{t["accent"]}">{esc(domain)}</text>'
        )

        # Two concise factual lines
        for j, ln in enumerate(lines):
            b.append(
                f'<text x="{ox + 22:g}" y="{78.5 + j * 19.5:.1f}" class="sans" font-size="13" '
                f'fill="{t["ink2"]}">{esc(ln)}</text>'
            )

        # Footer tags: uniform hairline chips (blue accent strictly on live ERP Web App)
        tx = ox + 22.0
        for k, tag in enumerate(tags):
            accent = is_app and k == 0
            c_svg, c_w = chip(tx, 112, tag, t, accent=accent, size=11, h=22, pad=8.5)
            b.append(c_svg)
            tx += c_w + 6
        assert tx <= ox + card_w - 16, f"Tag overflow on {slug}: {tx} > {ox + card_w - 16}"

        write(
            theme,
            f"work/{slug}.svg",
            svg(slot_w, slot_h, "\n".join(b), title=f"{title} ({domain}) — {' '.join(lines)}"),
        )


# ────────────────────────────── CORE STACK ──────────────────────────────

def build_stack(theme: str, t: dict[str, str]) -> None:
    """Open editorial stack matrix on transparent canvas (no rainbow stickers)."""
    header_h = 66
    row_h = 46
    w = W
    h = header_h + len(STACK) * row_h + 4

    b = [
        f'<text x="0" y="24" class="sans" font-size="22" font-weight="700" '
        f'letter-spacing="-0.4" fill="{t["ink"]}">Technical stack</text>',
        f'<text x="0" y="46" class="sans" font-size="13.5" fill="{t["ink3"]}">'
        f'Languages, frameworks, platforms, and security tooling used in production.</text>',
    ]

    for i, (category, items) in enumerate(STACK):
        ry = header_h + i * row_h
        b.append(f'<path d="M0 {ry}.5H{w}" stroke="{t["rule"]}"/>')
        b.append(
            f'<text x="0" y="{ry + row_h / 2 + 4.5:.1f}" class="sans" font-size="13" '
            f'font-weight="600" fill="{t["ink2"]}">{esc(category)}</text>'
        )
        cx = 166.0
        for item in items:
            c_svg, c_w = chip(cx, ry + (row_h - 25) / 2, item, t, size=11.5, h=25, pad=10)
            b.append(c_svg)
            cx += c_w + 7
        assert cx <= w + 2, f"Stack row '{category}' overflowed: {cx:.1f} > {w}"

    b.append(f'<path d="M0 {header_h + len(STACK) * row_h}.5H{w}" stroke="{t["rule"]}"/>')

    all_tools = ", ".join(item for _, items in STACK for item in items)
    write(theme, "stack.svg", svg(w, h, "\n".join(b), title=f"Technical stack: {all_tools}"))


# ──────────────────────────────── FOOTER ────────────────────────────────

def build_footer(theme: str, t: dict[str, str]) -> None:
    """Quiet editorial closing strip on transparent canvas."""
    w, h = W, 94
    b = [
        f'<path d="M0 .5H{w}" stroke="{t["rule"]}"/>',
        f'<text x="0" y="42" class="sans" font-size="16" font-weight="600" '
        f'letter-spacing="-0.2" fill="{t["ink"]}">'
        f'Open to consulting, product engineering, and senior roles</text>',
        f'<text x="0" y="66" class="sans" font-size="13.5" fill="{t["ink2"]}">'
        f'Based in Cairo, Egypt — collaborating remotely with teams across MENA, Europe, and Australia.</text>',
        f'<text x="{w - 18}" y="53" text-anchor="end" class="mono" font-size="12.5" '
        f'font-weight="500" fill="{t["accent"]}">{esc(EMAIL)}</text>',
        arrow_ne(w - 13, 42.5, t["accent"], 12.5),
    ]
    write(
        theme,
        "footer.svg",
        svg(
            w,
            h,
            "\n".join(b),
            title=f"Open to consulting, product engineering, and senior roles — {EMAIL}",
        ),
    )


def main() -> None:
    verify_theme_contrast()
    for theme, tokens in THEMES.items():
        print(f"Building assets/{theme}/ ...")
        build_hero(theme, tokens)
        build_buttons(theme, tokens)
        build_practice(theme, tokens)
        build_work(theme, tokens)
        build_stack(theme, tokens)
        build_footer(theme, tokens)
    print("Done.")


if __name__ == "__main__":
    main()
