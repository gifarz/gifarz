#!/usr/bin/env python3
"""Build the static SVG artwork used by the gifarz/gifarz profile README.

Generates:
  assets/hero-dark.svg, assets/hero-light.svg
  assets/projects/<slug>-dark.svg, assets/projects/<slug>-light.svg

The script only uses the Python standard library. Run it from anywhere:
    python scripts/build_assets.py
"""

from __future__ import annotations

import base64
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

SANS = "'Inter', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Menlo, Consolas, monospace"


def data_uri(path: Path) -> str:
    mime = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".svg": "image/svg+xml",
    }[path.suffix.lower()]
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


# ---------------------------------------------------------------------------
# Hero banner
# ---------------------------------------------------------------------------


def hero_svg(theme: str) -> str:
    dark = theme == "dark"
    c = (
        {
            "bg1": "#060B17",
            "bg2": "#0B1326",
            "bg3": "#0F1932",
            "ink": "#F8FAFC",
            "handle": "#7DD3FC",
            "muted": "#94A3B8",
            "grid": "#93C5FD",
            "grid_op": "0.06",
            "glow_a": "#3B82F6",
            "glow_a_op": "0.30",
            "glow_b": "#8B5CF6",
            "glow_b_op": "0.32",
            "border": "#93C5FD",
            "border_op": "0.18",
            "orbit": "#7DD3FC",
            "orbit_op": "0.36",
            "avatar_glow": "#60A5FA",
            "avatar_glow_op": "0.34",
            "ring1": "#38BDF8",
            "ring2": "#6366F1",
            "ring3": "#C084FC",
            "tag1": "#7DD3FC",
            "tag2": "#C4B5FD",
            "pill_fill": "#22C55E",
            "pill_fill_op": "0.10",
            "pill_stroke": "#4ADE80",
            "pill_stroke_op": "0.35",
            "pill_text": "#86EFAC",
            "pill_dot": "#4ADE80",
            "node_stroke": "#0B1326",
            "pixels": [("#38BDF8", "0.55"), ("#A78BFA", "0.45"), ("#34D399", "0.40")],
        }
        if dark
        else {
            "bg1": "#FFFFFF",
            "bg2": "#F4F8FF",
            "bg3": "#ECF2FF",
            "ink": "#0F172A",
            "handle": "#0369A1",
            "muted": "#64748B",
            "grid": "#2563EB",
            "grid_op": "0.055",
            "glow_a": "#60A5FA",
            "glow_a_op": "0.24",
            "glow_b": "#A78BFA",
            "glow_b_op": "0.22",
            "border": "#2563EB",
            "border_op": "0.16",
            "orbit": "#6366F1",
            "orbit_op": "0.36",
            "avatar_glow": "#60A5FA",
            "avatar_glow_op": "0.22",
            "ring1": "#0EA5E9",
            "ring2": "#6366F1",
            "ring3": "#A855F7",
            "tag1": "#2563EB",
            "tag2": "#7C3AED",
            "pill_fill": "#DCFCE7",
            "pill_fill_op": "1",
            "pill_stroke": "#16A34A",
            "pill_stroke_op": "0.35",
            "pill_text": "#15803D",
            "pill_dot": "#22C55E",
            "node_stroke": "#FFFFFF",
            "pixels": [("#60A5FA", "0.50"), ("#8B5CF6", "0.40"), ("#34D399", "0.45")],
        }
    )

    avatar = data_uri(ASSETS / "avatar.png")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 360" width="1280" height="360" role="img" aria-labelledby="heroTitle heroDesc">
  <title id="heroTitle">Gifar / gifarz — Building on-chain products people can actually use</title>
  <desc id="heroDesc">Profile banner for Gifar: DeFi, AI agents, on-chain data and creator monetization.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c['bg1']}"/>
      <stop offset="0.55" stop-color="{c['bg2']}"/>
      <stop offset="1" stop-color="{c['bg3']}"/>
    </linearGradient>
    <radialGradient id="glowA" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{c['glow_a']}" stop-opacity="{c['glow_a_op']}"/>
      <stop offset="1" stop-color="{c['glow_a']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{c['glow_b']}" stop-opacity="{c['glow_b_op']}"/>
      <stop offset="1" stop-color="{c['glow_b']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="avatarGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{c['avatar_glow']}" stop-opacity="{c['avatar_glow_op']}"/>
      <stop offset="1" stop-color="{c['avatar_glow']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c['ring1']}"/>
      <stop offset="0.5" stop-color="{c['ring2']}"/>
      <stop offset="1" stop-color="{c['ring3']}"/>
    </linearGradient>
    <linearGradient id="tag" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{c['tag1']}"/>
      <stop offset="1" stop-color="{c['tag2']}"/>
    </linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{c['grid']}" stroke-opacity="{c['grid_op']}" stroke-width="1"/>
    </pattern>
    <clipPath id="cardClip">
      <rect width="1280" height="360" rx="28"/>
    </clipPath>
    <clipPath id="avatarClip">
      <circle cx="1066" cy="181" r="102"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="1280" height="360" fill="url(#bg)"/>
    <rect width="1280" height="360" fill="url(#grid)"/>
    <circle cx="170" cy="10" r="430" fill="url(#glowA)"/>
    <circle cx="1150" cy="360" r="420" fill="url(#glowB)"/>

    <!-- pixel accents -->
    <g>
      <rect x="44" y="316" width="6" height="6" fill="{c['pixels'][0][0]}" opacity="{c['pixels'][0][1]}"/>
      <rect x="54" y="326" width="4" height="4" fill="{c['pixels'][0][0]}" opacity="0.28"/>
      <rect x="640" y="52" width="6" height="6" fill="{c['pixels'][1][0]}" opacity="{c['pixels'][1][1]}"/>
      <rect x="650" y="42" width="4" height="4" fill="{c['pixels'][1][0]}" opacity="0.25"/>
      <rect x="1234" y="318" width="6" height="6" fill="{c['pixels'][2][0]}" opacity="{c['pixels'][2][1]}"/>
      <rect x="1224" y="328" width="4" height="4" fill="{c['pixels'][2][0]}" opacity="0.22"/>
    </g>

    <!-- avatar system -->
    <circle cx="1066" cy="181" r="176" fill="url(#avatarGlow)"/>
    <g fill="none">
      <circle cx="1066" cy="181" r="158" stroke="{c['orbit']}" stroke-opacity="0.26" stroke-width="1.6" stroke-dasharray="1 11" stroke-linecap="round"/>
      <ellipse cx="1066" cy="181" rx="168" ry="72" transform="rotate(-24 1066 181)" stroke="{c['orbit']}" stroke-opacity="{c['orbit_op']}" stroke-width="1.6"/>
    </g>
    <circle cx="1209" cy="163" r="5.5" fill="{c['ring1']}" stroke="{c['node_stroke']}" stroke-width="3"/>
    <circle cx="915" cy="215" r="4.5" fill="{c['ring3']}" stroke="{c['node_stroke']}" stroke-width="3"/>
    <circle cx="1066" cy="181" r="112" fill="none" stroke="url(#ring)" stroke-opacity="0.22" stroke-width="1.5"/>
    <circle cx="1066" cy="181" r="108" fill="none" stroke="url(#ring)" stroke-width="4"/>
    <image x="964" y="79" width="204" height="204" href="{avatar}" clip-path="url(#avatarClip)" preserveAspectRatio="xMidYMid slice"/>

    <!-- copy -->
    <rect x="64" y="46" width="214" height="34" rx="17" fill="{c['pill_fill']}" fill-opacity="{c['pill_fill_op']}" stroke="{c['pill_stroke']}" stroke-opacity="{c['pill_stroke_op']}"/>
    <circle cx="85" cy="63" r="7" fill="{c['pill_dot']}" opacity="0.18">
      <animate attributeName="r" values="5;10;5" dur="2.6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.35;0;0.35" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="85" cy="63" r="4" fill="{c['pill_dot']}">
      <animate attributeName="opacity" values="1;0.55;1" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <text x="101" y="68" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing="1.5" fill="{c['pill_text']}">SHIPPING IN PUBLIC</text>

    <text x="64" y="156" font-family="{SANS}">
      <tspan font-size="80" font-weight="800" letter-spacing="-2.5" fill="{c['ink']}">Gifar</tspan>
      <tspan dx="18" font-size="24" font-weight="600" letter-spacing="0" font-family="{MONO}" fill="{c['handle']}">/ gifarz</tspan>
    </text>
    <text x="64" y="214" font-family="{SANS}" font-size="33" font-weight="700" letter-spacing="-0.5" fill="{c['ink']}">Building on-chain products</text>
    <text x="64" y="252" font-family="{SANS}" font-size="33" font-weight="700" letter-spacing="-0.5" fill="url(#tag)">people can actually use.</text>
    <text x="64" y="302" font-family="{MONO}" font-size="14.5" font-weight="500" letter-spacing="0.2" fill="{c['muted']}">DeFi · AI agents · on-chain data · creator monetization</text>
  </g>

  <rect x="0.75" y="0.75" width="1278.5" height="358.5" rx="27.25" fill="none" stroke="{c['border']}" stroke-opacity="{c['border_op']}" stroke-width="1.5"/>
</svg>
"""


# ---------------------------------------------------------------------------
# Featured project cards
# ---------------------------------------------------------------------------

PROJECTS = [
    {
        "slug": "quasar",
        "index": "01",
        "eyebrow": "STELLAR · SOROBAN",
        "title": "Quasar",
        "desc": (
            "Post-quantum smart treasury, passkey vault &",
            "HTTP 402 agent spend firewall on Stellar.",
        ),
        "tags": ["Stellar", "Soroban", "Rust"],
        "icon": "quasar.png",
        "tile_bg": None,
        "icon_pad": 0,
        "accent_dark": "#38BDF8",
        "accent_light": "#0369A1",
    },
    {
        "slug": "kestrel",
        "index": "02",
        "eyebrow": "GNO.LAND · DEFI",
        "title": "Kestrel",
        "desc": (
            "Fully on-chain O(log N) central limit order book",
            "& programmable Go hook-realm DEX on Gno.land.",
        ),
        "tags": ["Gno.land", "Go", "React"],
        "icon": "kestrel.jpg",
        "tile_bg": None,
        "icon_pad": 0,
        "accent_dark": "#FBBF24",
        "accent_light": "#B45309",
    },
    {
        "slug": "graveyard",
        "index": "03",
        "eyebrow": "SOLANA · RESEARCH",
        "title": "Graveyard",
        "desc": (
            "Survivorship-bias-free Solana DEX backtester",
            "& concentrated liquidity simulator for real LP P&L.",
        ),
        "tags": ["Solana", "TypeScript", "CoinGecko"],
        "icon": "graveyard.svg",
        "tile_bg": "#F8FAFC",
        "icon_pad": 9,
        "accent_dark": "#34D399",
        "accent_light": "#047857",
    },
    {
        "slug": "narrax",
        "index": "04",
        "eyebrow": "SOLANA · INTELLIGENCE",
        "title": "Narrax",
        "desc": (
            "Evidence-first narrative & smart-money research",
            "workspace for tracking emerging tokens and wallets.",
        ),
        "tags": ["Next.js", "Fastify", "Postgres"],
        "icon": "narrax.svg",
        "tile_bg": "#F8FAFC",
        "icon_pad": 8,
        "accent_dark": "#818CF8",
        "accent_light": "#4338CA",
    },
    {
        "slug": "pocketvault",
        "index": "05",
        "eyebrow": "SOLANA · CONSUMER",
        "title": "PocketVault",
        "desc": (
            "Save in Gold, S&P 500, Treasuries & top stocks on",
            "Solana — with plain-English price checks & safety.",
        ),
        "tags": ["Solana", "TypeScript", "CoinGecko"],
        "icon": "pocketvault.svg",
        "tile_bg": None,
        "icon_pad": 0,
        "accent_dark": "#FB923C",
        "accent_light": "#C2410C",
    },
    {
        "slug": "parallax",
        "index": "06",
        "eyebrow": "SOLANA · HACKATHON BUILD",
        "title": "Parallax",
        "desc": (
            "Event-hedged perps & dynamic pm-AMM terminal",
            "on Solana — both legs in one atomic transaction.",
        ),
        "tags": ["Anchor", "Solana", "pm-AMM"],
        "icon": "parallax.svg",
        "tile_bg": None,
        "icon_pad": 0,
        "accent_dark": "#C084FC",
        "accent_light": "#7E22CE",
    },
]


def card_svg(project: dict, theme: str) -> str:
    dark = theme == "dark"
    accent = project["accent_dark"] if dark else project["accent_light"]

    if dark:
        bg1, bg2 = "#0B1222", "#101A2F"
        title, desc, dot = "#F8FAFC", "#C7D2E4", "#94A3B8"
        glow_op, dot_op = "0.26", "0.18"
    else:
        bg1, bg2 = "#FFFFFF", "#F8FAFC"
        title, desc, dot = "#0F172A", "#475569", "#64748B"
        glow_op, dot_op = "0.13", "0.30"

    icon = data_uri(ASSETS / "icons" / project["icon"])
    tx, ty, ts = 554, 30, 54
    pad = project["icon_pad"]
    ix, iy, isize = tx + pad, ty + pad, ts - pad * 2

    tile_bg_rect = ""
    if project["tile_bg"]:
        tile_bg_rect = (
            f'  <rect x="{tx}" y="{ty}" width="{ts}" height="{ts}" rx="15" '
            f'fill="{project["tile_bg"]}"/>\n'
        )

    pills = []
    px = 36
    for tag in project["tags"]:
        width = round(len(tag) * 7.9 + 26, 1)
        pills.append(
            f'    <rect x="{px}" y="238" width="{width}" height="30" rx="9" '
            f'fill="{accent}" fill-opacity="{"0.10" if dark else "0.075"}" '
            f'stroke="{accent}" stroke-opacity="{"0.30" if dark else "0.26"}"/>\n'
            f'    <text x="{px + width / 2:.1f}" y="258" text-anchor="middle" '
            f'font-family="{MONO}" font-size="13" font-weight="700" fill="{accent}">{esc(tag)}</text>'
        )
        px += width + 8

    desc_lines = "\n".join(
        f'  <text x="36" y="{163 + i * 28}" font-family="{SANS}" font-size="19.5" '
        f'fill="{desc}">{esc(line)}</text>'
        for i, line in enumerate(project["desc"])
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 296" width="640" height="296" role="img" aria-labelledby="cardTitle cardDesc">
  <title id="cardTitle">{esc(project['title'])} — {esc(project['eyebrow'])}</title>
  <desc id="cardDesc">{esc(' '.join(project['desc']))}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{bg1}"/>
      <stop offset="1" stop-color="{bg2}"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{accent}" stop-opacity="{glow_op}"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.3" cy="1.3" r="1.1" fill="{dot}" opacity="{dot_op}"/>
    </pattern>
    <clipPath id="cardClip">
      <rect width="640" height="296" rx="24"/>
    </clipPath>
    <clipPath id="iconClip">
      <rect x="{tx}" y="{ty}" width="{ts}" height="{ts}" rx="15"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="640" height="296" fill="url(#bg)"/>
    <rect width="640" height="296" fill="url(#dots)" opacity="0.55"/>
    <circle cx="596" cy="18" r="200" fill="url(#glow)"/>
    <rect x="486" y="252" width="6" height="6" fill="{accent}" opacity="0.5"/>
    <rect x="476" y="262" width="4" height="4" fill="{accent}" opacity="0.25"/>
  </g>
  <rect x="0.75" y="0.75" width="638.5" height="294.5" rx="23.25" fill="none" stroke="{accent}" stroke-opacity="{"0.34" if dark else "0.24"}" stroke-width="1.5"/>

{tile_bg_rect}  <image x="{ix}" y="{iy}" width="{isize}" height="{isize}" href="{icon}" clip-path="url(#iconClip)" preserveAspectRatio="xMidYMid meet"/>
  <rect x="{tx - 0.5}" y="{ty - 0.5}" width="{ts + 1}" height="{ts + 1}" rx="15.5" fill="none" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.2"/>

  <text x="36" y="61" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="2.1" fill="{accent}">{esc(project['index'])} / {esc(project['eyebrow'])}</text>
  <text x="36" y="121" font-family="{SANS}" font-size="37" font-weight="800" letter-spacing="-0.8" fill="{title}">{esc(project['title'])}</text>
{desc_lines}
{chr(10).join(pills)}
  <g fill="none" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity="0.9">
    <path d="M589 262l15-15"/>
    <path d="M593 247h11v11"/>
  </g>
</svg>
"""


def main() -> None:
    projects_dir = ASSETS / "projects"
    projects_dir.mkdir(parents=True, exist_ok=True)

    for theme in ("dark", "light"):
        target = ASSETS / f"hero-{theme}.svg"
        target.write_text(hero_svg(theme), encoding="utf-8", newline="\n")
        print(f"wrote {target.relative_to(ROOT)}")

    for project in PROJECTS:
        for theme in ("dark", "light"):
            target = projects_dir / f"{project['slug']}-{theme}.svg"
            target.write_text(card_svg(project, theme), encoding="utf-8", newline="\n")
            print(f"wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
