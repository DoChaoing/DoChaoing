# /// script
# requires-python = ">=3.10"
# dependencies = ["Pillow>=11", "playwright>=1.50"]
# ///
"""Refresh the GitHub profile art from a sibling chaoblog checkout. Requires Chrome."""
from base64 import b64encode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT.parent / "chaoblog/themes/cyberpunk2077/source/lab-assets"
OUT = ROOT / "assets"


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
  <title>Chao Lab · AI 系统工程</title>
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
    <text x="111" y="95" font-family="Menlo,Consolas,monospace" font-size="19" font-weight="bold" letter-spacing="2" fill="#68f9ff">AI SYSTEMS ENGINEERING</text>
    {embedded("wordmark", 51, 121, 468)}
    <text x="60" y="271" font-family="PingFang SC,Microsoft YaHei,Noto Sans CJK SC,sans-serif" font-size="24" font-weight="500" letter-spacing="1.4" fill="#f8f4ff">源码阅读<tspan fill="#ff4c9b">　/　</tspan>架构笔记<tspan fill="#ff4c9b">　/　</tspan>可复现实验</text>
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


def write_track(name, paths, color):
    label = name.capitalize()
    (OUT / f"track-{name}.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="120" height="30">
  <title>{label}</title>
  <path d="M0 0H113L120 7V30H7L0 23Z" fill="#151129"/>
  <g transform="translate(10 6) scale(.75)" stroke="{color}" fill="none" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">{paths}</g>
  <text x="36" y="20" fill="{color}" font-family="Inter,Arial,sans-serif" font-size="14" font-weight="bold">{label}</text>
</svg>
""")


if __name__ == "__main__":
    banner = build_banner()
    (OUT / "night.svg").write_text(banner + "\n")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width":1120,"height":368},
                                device_scale_factor=1.5, reduced_motion="reduce")
        page.goto((OUT / "night.svg").as_uri())
        page.screenshot(path=OUT / "night.png", omit_background=True)
        avatar = browser.new_page(viewport={"width":1024,"height":1024}, device_scale_factor=2)
        avatar.set_content('<style>body{margin:0}</style>' + build_avatar())
        Image.open(BytesIO(avatar.screenshot())).resize(
            (1024, 1024), Image.Resampling.LANCZOS
        ).save(OUT / "avatar.png", optimize=True)
        browser.close()
    cyan, pink = "#5df6fb", "#ff74b1"
    write_track("agent", '<path d="M12 3v4m-2-4h4M4 10l3-3h10l3 3v9H4zM2 12v4m20-4v4M9 12v2m6-2v2"/>', cyan)
    write_track("systems", '<path d="M12 3 2 8l10 5 10-5zM2 12l10 5 10-5M2 16l10 5 10-5"/>', pink)
    write_track("retrieval", '<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>', cyan)
    write_track("inference", '<path d="M5 5h14v14H5zM9 9h6v6H9zM9 2v3m6-3v3M9 19v3m6-3v3M2 9h3m-3 6h3M19 9h3m-3 6h3"/>', pink)
