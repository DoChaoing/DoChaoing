# /// script
# requires-python = ">=3.10"
# dependencies = ["Pillow>=11", "playwright>=1.50", "fonttools>=4.55", "brotli>=1.1"]
# ///
"""Run uv run tools/profile.py with Chrome and sibling chaoblog and agent-recovery checkouts."""
from base64 import b64encode
from functools import lru_cache
from io import BytesIO
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT.parent / "chaoblog/themes/cyberpunk2077/source/lab-assets"
OUT = ROOT / "assets"
CYAN, PINK, WHITE = "#5df6fb", "#ff64ad", "#faf7ff"


@lru_cache
def glyphs(face):
    font = TTFont(ART.parent / "fonts" / f"{face}.woff2")
    location = {"wght": 760} if face == "grid" else {}
    return font.getGlyphSet(location=location), font.getBestCmap(), font["head"].unitsPerEm


def text(label, x, y, size, color=WHITE, face="angle", spacing=0, center=False):
    """Use outlines so the same lettering works in GitHub's sandboxed SVG images."""
    pen = SVGPathPen(None, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    width = 0
    for char in label:
        key = face if char.isascii() else ("text" if face == "mono" else "slant")
        fonts, cmap, em = glyphs(key)
        pen.glyphSet = fonts  # Resolve components in the current face, e.g. the dot of “i”.
        glyph = fonts[cmap[ord(char)]]
        s = size / em
        glyph.draw(TransformPen(pen, (s, 0, 0, -s, width, 0)))
        width += s * glyph.width + spacing
    left = x - (width - spacing) / 2 if center else x
    return f'<path transform="translate({left:.2f} {y})" fill="{color}" d="{pen.getCommands()}"/>'


def embedded(name, x, y, width):
    data = (ART / f"{name}.svg").read_text()
    size = data.split('viewBox="0 0 ')[1].split('"')[0]
    w, h = map(int, size.split())
    body = data.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return f'<svg x="{x}" y="{y}" width="{width}" height="{width*h/w}" viewBox="0 0 {size}" fill="#100b25" stroke-linejoin="round" stroke-linecap="round">{body}</svg>'


def build_banner():
    buf = BytesIO()
    ImageOps.fit(Image.open(ART / "skyline.webp"), (1680, 552)).save(
        buf, "JPEG", quality=87, optimize=True
    )
    background = b64encode(buf.getvalue()).decode()
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1120" height="368" viewBox="0 0 1120 368">
  <title>Mason.Chen · Chao Lab · 从 Java 系统架构到 AI 系统工程</title>
  <style>
    .signal {{transform-origin:865px 148px; opacity:0}}
    @media (prefers-reduced-motion:no-preference) {{
      .signal {{animation:pulse 4.2s ease-out infinite}}
      .light {{animation:glide 6s ease-in-out infinite}}
      .late {{animation-delay:-3.5s}}
    }}
    @keyframes pulse {{
      0%,58% {{transform:scale(.96);opacity:0}}
      64% {{opacity:.8}}
      92%,100% {{transform:scale(1.48);opacity:0}}
    }}
    @keyframes glide {{
      0% {{opacity:0;transform:translate(-20px,30px)}}
      26%,70% {{opacity:.95}}
      100% {{opacity:0;transform:translate(28px,-42px)}}
    }}
  </style>
  <clipPath id="frame"><path d="M0 0H1096L1120 24V368H24L0 344Z"/></clipPath>
  <g clip-path="url(#frame)">
    <rect width="1120" height="368" fill="#0b081a"/>
    <image width="1120" height="368" xlink:href="data:image/jpeg;base64,{background}"/>
    <linearGradient id="fade"><stop stop-color="#110927" stop-opacity=".55"/><stop offset=".36" stop-color="#0a071f" stop-opacity=".61"/><stop offset=".65" stop-color="#18092a" stop-opacity="0"/></linearGradient>
    <rect width="1120" height="368" fill="url(#fade)"/>
    <g fill="#ff2786" class="light"><path d="M25 198h4l-7 14h-4zM391 49h4l-5 9h-4zM537 267h5l-10 18h-5zM480 125h9l-16 30h-8z"/></g>
    <g fill="#5df6fb" class="light late"><path d="M65 340h7l-7 12h-7zM480 12h4l-5 10h-4zM604 178h4l-10 20h-4zM558 345h7l-10 18h-7z"/></g>
    {embedded("rin", 508, -4, 632)}
    <ellipse class="signal" cx="865" cy="148" rx="42" ry="45" stroke="#86ffff" stroke-width="2" fill="none"/>
    <path fill="#5df6fb" d="M66 79h7l-8 18h-7zM78 79h7l-8 18h-7zM90 79h7l-8 18h-7z"/>
    {text("MASON.CHEN", 111, 97, 25, CYAN, "grid", 3.4)}
    <path d="M376 88h135" stroke="#5df6fb" opacity=".4"/>
    <path d="M500 83h11v10h-11Z" fill="#5df6fb"/>
    {embedded("wordmark", 51, 121, 468)}
    {text("从 Java 系统架构到 AI 系统工程", 57, 279, 32, WHITE, "angle", 1.1)}
    <path d="M0 362H174L170 368H0ZM183 362h9l-4 6h-9zm18 0h9l-4 6h-9z" fill="#ff2984"/>
    <path d="M856 362h10l-4 6h-10zm18 0h10l-4 6h-10zm18 0h238v6H888z" fill="#54f8ff"/>
  </g>
</svg>"""


def build_avatar():
    # Leave enough space around the eyes and the earcup for GitHub's circular mask.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
        width="1024" height="1024" viewBox="0 0 600 600">
      <defs>
        <linearGradient id="rim" x1="0" y1="0.6" x2="1" y2="0.4">
          <stop stop-color="#35fbff"/><stop offset=".43" stop-color="#77f8ff"/>
          <stop offset=".47" stop-color="#fcfaff"/><stop offset=".52" stop-color="#ff348d"/>
          <stop offset="1" stop-color="#ff177f"/>
        </linearGradient>
        <linearGradient id="street" x1="0.3" y1="0" x2="0" y2=".8">
          <stop stop-color="#0e0829"/><stop offset=".7" stop-color="#44148b"/>
          <stop offset="1" stop-color="#ff0e88"/>
        </linearGradient>
        <pattern id="dots" width="11" height="11" patternUnits="userSpaceOnUse">
          <circle cx="5" cy="5" r="2" fill="#ff72f2"/>
        </pattern>
      </defs>
      <rect width="600" height="600" fill="url(#street)"/>
      <rect width="600" height="600" fill="url(#dots)" opacity=".42"/>
      <g transform="skewX(-29)" fill="#25fcff">
        <path d="M160 0h21v600h-21zM200 0h7v600h-7zM412 0h44v600h-44z"/>
        <path fill="#ff288a" d="M240 0h60v600h-60zM326 0h15v600h-15z"/>
      </g>
      {embedded("rin", -42, 8, 942)}
      <circle cx="300" cy="300" r="292" stroke="#0a091d" fill="none" stroke-width="17"/>
      <circle cx="300" cy="300" r="292" fill="none" stroke="url(#rim)" stroke-width="9"
              stroke-dasharray="580 11 19 11 19 11 752 11 19 11 19 11 360" transform="rotate(18 300 300)"/>
    </svg>"""


def build_recovery():
    """Each column is an independent run, starting at the same exit point."""
    data = json.loads((ROOT.parent / "agent-recovery/results.json").read_text())
    cells = []
    for x, label in [(15, "退出点"), (39, "重启时"), (63, "无键重试"), (87, "同键重试")]:
        cells.append(f'<svg x="{x}%" overflow="visible">{text(label, 0, 25, 15, "#cac5e5", center=True)}</svg>')
    for key, title, y in [("dispatching", "调用前", 62), ("committed", "提交后", 104)]:
        blind, keyed = data[key]["blind"], data[key]["keyed"]
        assert blind["before"] == keyed["before"] == "dispatching"
        assert blind["tickets_before"] == keyed["tickets_before"]
        assert blind["exit"] == keyed["exit"]
        exit_label = f'exit {blind["exit"]}'
        cells.append(f'''<svg x="15%" overflow="visible">
          <g class="id">{text(exit_label, -88, y, 13, "#b7acd7", "mono")}</g>
          {text(title, 0, y, 17, WHITE, center=True)}</svg>''')
        values = [blind["tickets_before"], blind["tickets_after"], keyed["tickets_after"]]
        colors = ["#bcbacf", PINK if blind["tickets_after"] > 1 else WHITE, CYAN]
        for x, val, color in zip([39, 63, 87], values, colors):
            bars = ''.join(f'<rect x="{8*i}" width="5" height="14" rx="1"/>' for i in range(val))
            cells.append(f'''<svg x="{x}%" overflow="visible">
              {text(f"{val} 张", 0, y, 19, color, center=True)}
              <g class="ticket" transform="translate(26 {y-13})" fill="{color}">{bars}</g></svg>''')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="124">
      <title>Agent Recovery · 两个退出点的工单数对比</title>
      <style>
        .id,.ticket {{display:none}}
        @media(min-width:450px) {{.ticket {{display:inline}}}}
        @media(min-width:660px) {{.id {{display:inline}}}}
        @media(prefers-reduced-motion:no-preference) {{
          .signal {{animation:scan 4.8s ease-in-out infinite}}
          @keyframes scan {{0%,15% {{transform:translateX(0);opacity:0}} 25%,55% {{opacity:1}} 70%,100% {{transform:translateX(78%);opacity:0}}}}
        }}
      </style>
      <linearGradient id="base" x2=".9" y2=".4"><stop stop-color="#191130"/><stop offset="1" stop-color="#0b0a1c"/></linearGradient>
      <rect width="100%" height="100%" fill="url(#base)" rx="5"/>
      <rect x="51%" y="76" width="24%" height="41" fill="#ff277d" opacity=".1"/>
      <rect x="75%" y="35" width="24%" height="82" fill="#41f5fb" opacity=".065"/>
      <g stroke="#39304f"><line x1="1%" y1="35" x2="99%" y2="35"/><line x1="1%" y1="76" x2="99%" y2="76"/></g>
      <path d="M0 14V2H24" fill="none" stroke="{CYAN}" stroke-width="3"/>
      <rect class="signal" x="1%" y="34" width="18%" height="2" opacity="0" fill="{CYAN}"/>
      {''.join(cells)}
    </svg>"""


def write_track(name, label, short, chart, color):
    # GitHub scales the columns but keeps the SVG viewport 88px high.
    (OUT / f"lab-{name}.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="88">
  <title>{name.capitalize()} · {label}</title>
  <style>
    .copy {{transform:translate(17px,0)}}
    .short {{display:none}}
    @media(max-width:365px) {{.long {{display:none}} .short {{display:inline}}}}
    @media(max-width:285px) {{.chart {{display:none}}}}
    @media(max-width:185px) {{.copy {{transform:translate(10px,5px) scale(.85)}}}}
    @media(max-width:145px) {{.copy {{transform:translate(8px,9px) scale(.76)}} .go {{display:none}}}}
    @media(max-width:130px) {{.copy {{transform:translate(7px,11px) scale(.7)}}}}
  </style>
  <linearGradient id="panel"><stop stop-color="#100c22"/><stop offset="1" stop-color="#1b1531"/></linearGradient>
  <rect width="100%" height="100%" rx="5" fill="url(#panel)"/>
  <path d="M0 0h40l-3 4H0zm45 0h6l-3 4h-6zm10 0h6l-3 4h-6z" fill="{color}"/>
  <g class="copy">
    {text(name.upper(), 0, 31, 13, color, "grid", 1)}
    <g class="long">{text(label, 0, 66, 22, WHITE, "angle", .55)}</g>
    <g class="short">{text(short, 0, 66, 22, WHITE, "angle", .55)}</g>
  </g>
  <svg x="100%" overflow="visible">
    <path class="go" d="M-23 24l10-10h-9m9 0v9" fill="none" stroke="{color}" stroke-width="1.7"/>
    <g class="chart" transform="translate(-108 36)" fill="{color}">{chart}</g>
  </svg>
</svg>
""")


if __name__ == "__main__":
    banner = build_banner()
    (OUT / "mason.svg").write_text(banner + "\n")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width":1120,"height":368},
                                device_scale_factor=1.5, reduced_motion="reduce")
        page.goto((OUT / "mason.svg").as_uri())
        page.screenshot(path=OUT / "mason.png", omit_background=True)
        avatar = browser.new_page(viewport={"width":1024,"height":1024}, device_scale_factor=2)
        avatar.set_content('<style>body{margin:0}</style>' + build_avatar())
        Image.open(BytesIO(avatar.screenshot())).resize(
            (1024, 1024), Image.Resampling.LANCZOS
        ).save(OUT / "avatar.png", optimize=True)
        browser.close()
    (OUT / "recovery-runs.svg").write_text(build_recovery() + "\n")
    write_track("agent", "只走 2 步，怎么查了 6 次？", "2 步，6 次查询？",
                '<path d="M14 4v9M14 9H3v4M14 9h11v4M60 4v9M60 9H49v4M60 9h11v4" stroke="#97a4bd" fill="none"/>'
                + ''.join(f'<rect x="{x}" y="18" width="6" height="14"/>' for x in (0,11,22,46,57,68))
                + '<circle cx="14" cy="3" r="4"/><circle cx="60" cy="3" r="4"/>', CYAN)
    write_track("systems", "4 轮调用，12 次请求？", "4 轮 12 次请求？",
                ''.join(f'<rect x="{21*i}" y="{12*j}" width="16" height="8" rx="1.5" opacity="{1-j*.2}"/>'
                        for i in range(4) for j in range(3)), PINK)
    write_track("retrieval", "检索命中却缺一半证据？", "命中却缺证据？",
                '<rect width="78" height="10"/><rect y="21" width="78" height="10" opacity=".2"/>'
                '<rect y="21" width="39" height="10"/>', PINK)
    write_track("inference", "8 GiB 能撑几路对话？", "8 GiB 撑几路？",
                ''.join(f'<rect x="{10*i}" y="{j*18}" width="7" height="14" opacity="{1 if j or i<2 else .2}"/>'
                        for i in range(8) for j in range(2)), CYAN)
