# /// script
# requires-python = ">=3.10"
# dependencies = ["Pillow>=11", "playwright>=1.50", "fonttools>=4.55", "brotli>=1.1"]
# ///
"""Run uv run tools/profile.py with Chrome and sibling chaoblog, ChaoInfer and agent-recovery checkouts."""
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
  <title>Mason.Chen · AI Systems Engineer · 分布式系统 / 大模型推理架构 / AI 基础设施</title>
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
    {text("分布式系统  /  大模型推理架构  /  AI 基础设施", 57, 276, 26, WHITE, "angle", .45)}
    {text("AI SYSTEMS ENGINEER", 59, 317, 17, CYAN, "grid", 2.8)}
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
    """Compare two retry policies for each possible state of a repair request."""
    data = json.loads((ROOT.parent / "agent-recovery/results.json").read_text())
    cells = []
    for x, label in [(18, "助手退出时"), (50, "直接重试"), (82, "带原编号重试")]:
        cells.append(f'<svg x="{x}%" overflow="visible">{text(label, 0, 25, 15, "#cac5e5", center=True)}</svg>')
    for key, title, before, y in [("dispatching", "请求未发出", 0, 62), ("committed", "工单已建好", 1, 104)]:
        blind, keyed = data[key]["blind"], data[key]["keyed"]
        assert blind["before"] == keyed["before"] == "dispatching"
        assert blind["tickets_before"] == keyed["tickets_before"] == before
        assert blind["exit"] == keyed["exit"]
        cells.append(f'<svg x="18%" overflow="visible">{text(title, 0, y, 16, WHITE, center=True)}</svg>')
        for x, val, color in [(50, blind["tickets_after"], PINK if blind["tickets_after"] > 1 else WHITE),
                              (82, keyed["tickets_after"], CYAN)]:
            bars = ''.join(f'<rect x="{8*i}" width="5" height="14" rx="1"/>' for i in range(val))
            cells.append(f'''<svg x="{x}%" overflow="visible">
              {text(f"{val} 张", 0, y, 19, color, center=True)}
              <g class="ticket" transform="translate(26 {y-13})" fill="{color}">{bars}</g></svg>''')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="124">
      <title>同一次报修，助手重启后会留下几张工单？</title>
      <style>
        .ticket {{display:none}}
        @media(min-width:450px) {{.ticket {{display:inline}}}}
        @media(prefers-reduced-motion:no-preference) {{
          .signal {{animation:scan 4.8s ease-in-out infinite}}
          @keyframes scan {{0%,15% {{transform:translateX(0);opacity:0}} 25%,55% {{opacity:1}} 70%,100% {{transform:translateX(78%);opacity:0}}}}
        }}
      </style>
      <linearGradient id="base" x2=".9" y2=".4"><stop stop-color="#191130"/><stop offset="1" stop-color="#0b0a1c"/></linearGradient>
      <rect width="100%" height="100%" fill="url(#base)" rx="5"/>
      <rect x="34%" y="76" width="32%" height="41" fill="#ff277d" opacity=".1"/>
      <rect x="66%" y="35" width="33%" height="82" fill="#41f5fb" opacity=".065"/>
      <g stroke="#39304f"><line x1="1%" y1="35" x2="99%" y2="35"/><line x1="1%" y1="76" x2="99%" y2="76"/></g>
      <path d="M0 14V2H24" fill="none" stroke="{CYAN}" stroke-width="3"/>
      <rect class="signal" x="1%" y="34" width="18%" height="2" opacity="0" fill="{CYAN}"/>
      {''.join(cells)}
    </svg>"""


def attention_maps(page):
    """Use the lab's actual reference scores and four 16 x 16 blocks."""
    page.add_script_tag(content=(ROOT.parent / "chaoblog/source/lab/files/attention/core.js").read_text())
    return page.evaluate("""() => {
      const a = Attention, n = 512;
      const {scores} = a.dense(a.inputs(n),true);
      const canvas = document.createElement('canvas');
      function png(r, c, size) {
        canvas.width = canvas.height = size;
        const ctx = canvas.getContext('2d');
        const image = ctx.createImageData(size,size);
        for (let y = 0; y < size; ++y) for (let x = 0; x < size; ++x) {
          const score = scores[(r+y)*n+c+x];
          if (Number.isFinite(score)) image.data.set([...a.color(score),255],(y*size+x)*4);
        }
        ctx.putImageData(image,0,0);
        if (size !== n) return canvas.toDataURL();
        const small = document.createElement('canvas');
        small.width = small.height = 320;
        small.getContext('2d').drawImage(canvas,0,0,320,320);
        return small.toDataURL();
      }
      const blocks = [[21,17],[21,13],[21,5],[21,9]];
      return [png(0,0,n),blocks.map(([r,c]) => [r,c,png(r*16,c*16,16)])];
    }""")


def build_attention(page):
    matrix, blocks = attention_maps(page)
    frames = []
    for i, (r, c, png) in enumerate(blocks):
        x, y = 5*c, 5*r
        frames.append(f"""<g class="sample s{i}" style="animation-delay:{i*2-8}s">
          <path class="zoom" d="M{x+5} {y}L195 26M{x+5} {y+5}L195 138" stroke="#e4faff" stroke-opacity=".6" stroke-dasharray="3 3"/>
          <rect x="{x-2}" y="{y-2}" width="9" height="9" fill="none" stroke="#07061d" stroke-width="4"/>
          <rect x="{x-2}" y="{y-2}" width="9" height="9" fill="none" stroke="white" stroke-width="2"/>
          <g class="zoom">
            <image x="195" y="26" width="112" height="112" style="image-rendering:pixelated" xlink:href="{png}"/>
            <rect x="195" y="26" width="112" height="112" fill="url(#tile)" stroke="{CYAN}"/>
          </g>
        </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="100%" height="208">
  <title>WebGPU 分块注意力内核 · 点击运行在线 Softmax，并与 CPU 双精度计算对照</title>
  <style>
    .copy {{transform:translate(30px,0)}}
    .diagram {{transform:translate(-345px,16px)}}
    .sample,.short {{opacity:0}}
    .s0 {{opacity:1}}
    @media (prefers-reduced-motion:no-preference) {{
      .sample {{animation:cycle 8s steps(1,end) infinite}}
      @keyframes cycle {{0% {{opacity:1}} 25%,100% {{opacity:0}}}}
    }}
    @media(max-width:702px) {{
      .diagram {{transform:translate(-279px,32px) scale(.8)}}
      .copy {{transform:translate(22px,12px) scale(.88)}}
    }}
    @media(max-width:564px) {{
      .zoom {{display:none}}
      .diagram {{transform:translate(-168px,28px) scale(.86)}}
      .copy {{transform:translate(20px,18px) scale(.82)}}
    }}
    @media(max-width:445px) {{
      .diagram {{transform:translate(-137px,45px) scale(.73)}}
      .copy {{transform:translate(16px,18px) scale(.83)}}
      .long {{display:none}} .short {{opacity:1}}
    }}
    @media(max-width:330px) {{
      .diagram {{transform:translate(-104px,58px) scale(.57)}}
      .copy {{transform:translate(12px,29px) scale(.73)}}
    }}
    @media(max-width:273px) {{
      .copy {{transform:translate(9px,34px) scale(.67)}}
      .diagram {{transform:translate(-93px,67px) scale(.5)}}
      .matrix-label {{display:none}}
    }}
    @media(max-width:225px) {{.diagram {{display:none}}}}
  </style>
  <defs>
    <linearGradient id="bg" x1="0" x2="1" y1=".4" y2=".8"><stop stop-color="#100c24"/><stop offset="1" stop-color="#211338"/></linearGradient>
    <pattern id="grid" patternUnits="userSpaceOnUse" width="20" height="20"><circle cx="1" cy="1" r=".85" fill="#aa94f7" opacity=".24"/></pattern>
    <pattern id="tile" x="195" y="26" patternUnits="userSpaceOnUse" width="7" height="7"><path d="M7 0H0V7" fill="none" stroke="#0a0816" stroke-width="2"/></pattern>
    <pattern id="matrix" patternUnits="userSpaceOnUse" width="5" height="5"><path d="M5 0H0V5" fill="none" stroke="#0d0b28" stroke-width="1"/></pattern>
  </defs>
  <rect width="100%" height="208" rx="5" fill="url(#bg)"/>
  <rect width="100%" height="208" rx="5" fill="url(#grid)"/>
  <path d="M0 0H92L89 4H0ZM98 0h9l-3 4h-9zm16 0h9l-3 4h-9z" fill="{PINK}"/>
  <g class="copy">
    <g stroke="{CYAN}" fill="none" stroke-width="1.6">
      <rect x="1" y="25" width="16" height="16" rx="2"/><rect x="6" y="30" width="6" height="6"/>
      <path d="M5 22v3m8-3v3m-8 16v3m8-3v3M-2 29h3m-3 8h3m16-8h3m-3 8h3"/>
    </g>
    {text("WEBGPU", 31, 39, 16, CYAN, "grid", 2)}
    {text("/  WGSL", 154, 39, 15, PINK, "mono")}
    <g class="long">
      {text("分块注意力内核", -2, 94, 40, WHITE, "angle", 1)}
      {text("Online Softmax  /  CPU 双精度校验", 0, 126, 16, "#ddd5fb", "mono")}
    </g>
    <g class="short">
      {text("分块注意力内核", -1, 94, 33, WHITE, "angle", .4)}
      {text("Online Softmax", 0, 126, 18, "#ddd5fb", "mono")}
    </g>
    <path d="M0 147H165L174 156V185H9L0 176Z" fill="{CYAN}"/>
    <path d="M18 159v14l11-7Z" fill="#0b0c20"/>
    {text("在浏览器运行", 42, 173, 19, "#0a0a20", "angle", 1)}
    <path d="M148 171l10-10m-9 0h9v9" stroke="#0b0c20" stroke-width="1.9" fill="none"/>
  </g>
  <svg x="100%" overflow="visible">
    <g class="diagram">
      <rect width="160" height="160" fill="#130f29" stroke="#4a3871"/>
      <image width="160" height="160" xlink:href="{matrix}"/>
      <rect width="160" height="160" fill="url(#matrix)"/>
      <g stroke="{CYAN}" stroke-width="2" fill="none"><path d="M-1 10V-1H10M150 161h11v-11"/></g>
      <g class="matrix-label">{text("512 x 512", 80, 181, 13, WHITE, "mono", 1, True)}</g>
      <g class="zoom">
        {text("16 x 16", 251, 159, 13, CYAN, "mono", 1, True)}
        {text("SCORE TILE", 251, 15, 11, "#e0ceff", "mono", 1.2, True)}
      </g>
      {''.join(frames)}
    </g>
  </svg>
</svg>"""


def build_infer(page):
    source = (ROOT.parent / "ChaoInfer/sim.mjs").read_text()
    data = page.evaluate("""async source => {
        const {simulate}=await import(URL.createObjectURL(new Blob([source],{type:'text/javascript'})));
        const run=simulate();
        return [run.time,simulate({continuous:false}).time,[28,30,36,62].map(i=>[i,...run.frames[i].pages])];
    }""", source)
    current, baseline, frames = data
    samples = []
    for i, (step, *pages) in enumerate(frames):
        assert len(pages) == 256
        cells = []
        for j, owner in enumerate(pages):
            color = PINK if owner < 0 else "#3d335b" if not owner else "#45e5e8"
            cells.append(f'<path fill="{color}" d="M{j%16*10} {j//16*10}h8v8h-8z"/>')
        samples.append(f'<g class="frame f{i}" style="animation-delay:{i*2-8}s">{"".join(cells)}'
                       + text(f"KV {256-pages.count(0)} / 256",80,179,14,WHITE,"mono",1,True) + '</g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="208">
    <title>ChaoInfer · 24 个请求 · 固定批次 {baseline} 步，连续批处理 {current} 步（模拟）</title>
    <style>
      .copy{{transform:translate(30px,0)}} .grid{{transform:translate(-205px,15px)}}
      .frame,.short{{opacity:0}} .f0{{opacity:1}}
      @media(prefers-reduced-motion:no-preference){{
        .frame{{animation:show 8s steps(1,end) infinite}}
        @keyframes show{{0%{{opacity:1}}25%,100%{{opacity:0}}}}
      }}
      @media(max-width:600px){{.copy{{transform:translate(18px,14px) scale(.86)}} .grid{{transform:translate(-168px,30px) scale(.82)}}}}
      @media(max-width:520px){{.long{{display:none}} .short{{opacity:1}} .grid{{transform:translate(-142px,38px) scale(.74)}}}}
      @media(max-width:350px){{.copy{{transform:translate(12px,23px) scale(.76)}} .grid{{transform:translate(-115px,49px) scale(.61)}}}}
      @media(max-width:295px){{.copy{{transform:translate(9px,33px) scale(.68)}} .grid{{transform:translate(-90px,60px) scale(.49)}}}}
    </style>
    <defs><linearGradient id="bg"><stop stop-color="#110c26"/><stop offset="1" stop-color="#25153e"/></linearGradient>
    <pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle r="1" cx="1" cy="1" fill="#8773bd" opacity=".23"/></pattern></defs>
    <rect width="100%" height="208" fill="url(#bg)"/><rect width="100%" height="208" fill="url(#dots)"/>
    <path fill="{PINK}" d="M0 0h96l-4 4H0z"/>
    <g class="copy">
    {text("CHAO",0,40,22,CYAN,"grid",1.5)}{text("INFER",94,40,22,PINK,"grid",1.5)}
    <g class="long">{text("大模型推理调度实验室",0,92,36,WHITE,"angle",.5)}
    {text("显存分页模拟  /  Java 网关实测",0,126,17,"#e0dafb","mono")}</g>
    <g class="short">{text("推理调度实验室",0,91,30,WHITE,"angle")}
    {text("每格 8 MiB 显存",0,125,19,WHITE,"mono")}</g>
    <path fill="{CYAN}" d="M0 147H170l10 10v29H10L0 176Z"/>
    {text("查看显存分配",16,174,20,"#0c0921","angle",1)}
    <path d="M151 172l11-11m-10 0h10v10" fill="none" stroke="#0c0921" stroke-width="2"/>
    <g class="long">
      <path fill="#45e5e8" d="M202 160h11v11h-11z"/>
      <path fill="{PINK}" d="M263 160h11v11h-11z"/>
      <path fill="#3d335b" stroke="#9485bb" d="M324 160h11v11h-11z"/>
      {text("私有",219,172,15,WHITE,"mono")}
      {text("前缀",280,172,15,WHITE,"mono")}
      {text("空闲",341,172,15,WHITE,"mono")}
    </g>
    </g><svg x="100%" overflow="visible"><g class="grid">{''.join(samples)}</g></svg></svg>"""


def write_track(name, label, result, chart, color):
    # GitHub scales the columns but keeps the SVG viewport 104px high.
    (OUT / f"lab-{name}.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="104">
  <title>{name.capitalize()} · {label}</title>
  <style>
    .copy {{transform:translate(17px,0)}}
    @media(max-width:285px) {{.chart {{display:none}}}}
    @media(max-width:185px) {{.copy {{transform:translate(11px,6px) scale(.87)}}}}
    @media(max-width:155px) {{.copy {{transform:translate(9px,11px) scale(.8)}} .go {{display:none}}}}
    @media(max-width:132px) {{.copy {{transform:translate(7px,15px) scale(.72)}}}}
  </style>
  <linearGradient id="panel"><stop stop-color="#100c22"/><stop offset="1" stop-color="#1b1531"/></linearGradient>
  <rect width="100%" height="100%" rx="5" fill="url(#panel)"/>
  <path d="M0 0h40l-3 4H0zm45 0h6l-3 4h-6zm10 0h6l-3 4h-6z" fill="{color}"/>
  <g class="copy">
    {text(name.upper(), 0, 26, 12, color, "grid", 1)}
    {text(label, 0, 60, 23, WHITE, "angle", .55)}
    {text(result, 0, 87, 14, "#d4ccec", "mono")}
  </g>
  <svg x="100%" overflow="visible">
    <path class="go" d="M-23 24l10-10h-9m9 0v9" fill="none" stroke="{color}" stroke-width="1.7"/>
    <g class="chart" transform="translate(-108 43)" fill="{color}">{chart}</g>
  </svg>
</svg>
""")


def write_link(key, label, icon):
    (OUT / f"nav-{key}.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="44">
  <title>{label}</title>
  <style>
    .nav {{transform:translate(-52px,0)}}
    @media(max-width:125px) {{.nav {{transform:translate(-44px,4px) scale(.83)}}}}
    @media(max-width:98px) {{.icon {{display:none}} .nav {{transform:translate(-29px,4px) scale(.8)}} .caption {{transform:translateX(-32px)}}}}
    @media(max-width:70px) {{.nav {{transform:translate(-25px,6px) scale(.7)}}}}
  </style>
  <rect width="100%" height="44" rx="4" fill="#21183b"/>
  <svg x="50%" overflow="visible"><g class="nav">
    <g class="icon" fill="none" stroke="{CYAN if key != 'rss' else PINK}" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" transform="translate(0 11)">{icon}</g>
    <g class="caption">{text(label, 32, 29, 19, WHITE, "angle", 1)}</g>
  </g></svg>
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
        (OUT / "attention.svg").write_text(build_attention(browser.new_page()) + "\n")
        (OUT / "infer.svg").write_text(build_infer(browser.new_page()) + "\n")
        avatar = browser.new_page(viewport={"width":1024,"height":1024}, device_scale_factor=2)
        avatar.set_content('<style>body{margin:0}</style>' + build_avatar())
        Image.open(BytesIO(avatar.screenshot())).resize(
            (1024, 1024), Image.Resampling.LANCZOS
        ).save(OUT / "avatar.png", optimize=True)
        browser.close()
    (OUT / "recovery-runs.svg").write_text(build_recovery() + "\n")
    write_track("agent", "工具调用编排", "2 步 / 6 次查询",
                '<path d="M14 4v9M14 9H3v4M14 9h11v4M60 4v9M60 9H49v4M60 9h11v4" stroke="#97a4bd" fill="none"/>'
                + ''.join(f'<rect x="{x}" y="18" width="6" height="14"/>' for x in (0,11,22,46,57,68))
                + '<circle cx="14" cy="3" r="4"/><circle cx="60" cy="3" r="4"/>', CYAN)
    write_track("systems", "多层重试放大", "4 轮 / 12 次传输",
                ''.join(f'<rect x="{21*i}" y="{12*j}" width="16" height="8" rx="1.5" opacity="{1-j*.2}"/>'
                        for i in range(4) for j in range(3)), PINK)
    write_track("retrieval", "RAG 检索评测", "命中 / 覆盖 50%",
                '<rect width="78" height="10"/><rect y="21" width="78" height="10" opacity=".2"/>'
                '<rect y="21" width="39" height="10"/>', PINK)
    write_track("inference", "GQA 显存预算", "8 GiB / 8 路 8K",
                ''.join(f'<rect x="{10*i}" y="{j*18}" width="7" height="14" opacity="{1 if j or i<2 else .2}"/>'
                        for i in range(8) for j in range(2)), CYAN)
    write_link("lab", "在线实验", '<path d="M7 2h8M9 2v7L3 19q-1 2 2 2h12q3 0 2-2L13 9V2M6 14h10"/>')
    write_link("models", "模型选型", '<path d="M11 2l10 5-10 5L1 7zM1 11l10 5 10-5M1 15l10 5 10-5"/>')
    write_link("notes", "技术笔记", '<path d="M11 5Q6 2 1 4v15q5-2 10 1 5-3 10-1V4q-5-2-10 1v15"/>')
    write_link("rss", "订阅更新", '<path d="M3 3a16 16 0 0 1 16 16M3 9a10 10 0 0 1 10 10"/><circle cx="5" cy="17" r="2"/>')
