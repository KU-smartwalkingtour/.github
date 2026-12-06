"""Generate the animated pixel-art banner for KU Smart Walking Tour (1280x340 SVG, SMIL)."""
import html
import os
import random
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 340
random.seed(7)
LOGO_PNG = sys.argv[1]
OUT_DIR = sys.argv[2]


def runs(grid, palette, px, ox=0, oy=0):
    """grid: list of strings; merge horizontal runs of same color into rects."""
    out = []
    for y, row in enumerate(grid):
        x = 0
        while x < len(row):
            c = row[x]
            if c == "." or c not in palette:
                x += 1
                continue
            x2 = x
            while x2 < len(row) and row[x2] == c:
                x2 += 1
            out.append(
                f'<rect x="{ox + x * px}" y="{oy + y * px}" width="{(x2 - x) * px}" height="{px}" fill="{palette[c]}"/>'
            )
            x = x2
    return "".join(out)


def bitmap_runs(img, px, ox, oy, color_of):
    """img: PIL image; color_of(pixel)->hex or None."""
    w, h = img.size
    pix = img.load()
    out = []
    for y in range(h):
        x = 0
        while x < w:
            c = color_of(pix[x, y])
            if c is None:
                x += 1
                continue
            x2 = x
            while x2 < w and color_of(pix[x2, y]) == c:
                x2 += 1
            out.append(f'<rect x="{ox + x * px}" y="{oy + y * px}" width="{(x2 - x) * px}" height="{px}" fill="{c}"/>')
            x = x2
    return "".join(out)


# ---------- pixel logo ----------
def pixel_logo(n=44, size=220, ox=70, oy=52):
    im = Image.open(LOGO_PNG).convert("RGBA").resize((n, n), Image.LANCZOS)
    alpha = im.getchannel("A")
    def mix(a, b, t):
        return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    top, bot = (0x22, 0xB9, 0x7D), (0x0A, 0x65, 0x42)
    pal = [mix(top, bot, t / 5) for t in range(6)]
    pal += [mix(c, (0x08, 0x4F, 0x33), 0.45) for c in pal[2:]]
    pal += [(255, 255, 255), (0xFF, 0xD0, 0x5C), (0xFF, 0xBE, 0x3B)]
    src = im.convert("RGB")
    rgb = Image.new("RGB", src.size)
    sp, rp = src.load(), rgb.load()
    for yy in range(n):
        for xx in range(n):
            c = sp[xx, yy]
            rp[xx, yy] = min(pal, key=lambda q: sum((q[i] - c[i]) ** 2 for i in range(3)))
    a = alpha.load()
    p = rgb.load()
    px = size / n

    def color_of_xy(x, y):
        if a[x, y] < 128:
            return None
        r, g, b = p[x, y]
        return f"#{r:02X}{g:02X}{b:02X}"

    # build via a tiny wrapper image of hex strings
    out = []
    for y in range(n):
        x = 0
        while x < n:
            c = color_of_xy(x, y)
            if c is None:
                x += 1
                continue
            x2 = x
            while x2 < n and color_of_xy(x2, y) == c:
                x2 += 1
            out.append(
                f'<rect x="{ox + x * px:.2f}" y="{oy + y * px:.2f}" width="{(x2 - x) * px + 0.3:.2f}" height="{px + 0.3:.2f}" fill="{c}"/>'
            )
            x = x2
    return "".join(out)


# ---------- pixel title ----------
def pixel_text(text, font_path, size, px, ox, oy, color):
    f = ImageFont.truetype(font_path, size)
    l, t, r, b = f.getbbox(text)
    im = Image.new("1", (r + 4, b + 4), 0)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.text((0, 0), text, font=f, fill=1)
    width = r
    return bitmap_runs(im, px, ox, oy - t * px, lambda v: color if v else None), width * px


# ---------- walker sprites (12 x 16) ----------
HEAD = [
    "....HHHH....",
    "...HHHHHH...",
    "...HHSSSS...",
    "...HSSSES...",
    "...HSSSSS...",
    "....SSSS....",
]
F1 = HEAD + [
    "..YYGGGG....",
    "..YYGGGGG...",
    "..YYGGGGSS..",
    "..yyDDDD....",
    "....PPPP....",
    "...pp..PP...",
    "..pp....PP..",
    "..pp.....PP.",
    ".kk......KK.",
]
F2 = HEAD + [
    "..YYGGGG....",
    "..YYGGGG....",
    "..YYGGSG....",
    "..yyDDSD....",
    "....PPPP....",
    "....PPp.....",
    "....PPp.....",
    "....PPp.....",
    "....KKKk....",
]
F3 = HEAD + [
    "..YYGGGG....",
    "..YYGGGG....",
    "..YYGGGG....",
    "..yyDDDD....",
    "....PPPP....",
    "...PP..pp...",
    "..PP....pp..",
    "..PP.....pp.",
    ".KK......kk.",
]


def walker_frames(palette, px):
    """returns svg for a right-facing animated walker whose feet sit at y=0, x=0 is left edge."""
    h = len(F1)
    dur = "0.56s"
    frames = [
        (F1, 0, "1;0;0;0"),
        (F2, -1, "0;1;0;1"),
        (F3, 0, "0;0;1;0"),
    ]
    out = []
    for grid, dy, vals in frames:
        out.append(
            f'<g opacity="{vals[0]}">{runs(grid, palette, px, 0, (dy - h) * px)}'
            f'<animate attributeName="opacity" values="{vals}" keyTimes="0;0.25;0.5;0.75" calcMode="discrete" dur="{dur}" repeatCount="indefinite"/></g>'
        )
    return "".join(out)


def walker(palette, px, x0, x1, y, dur, begin="0s"):
    w = 12 * px
    sprite = walker_frames(palette, px)
    # outer: move back and forth; inner: face right on the way out, left on the way back
    return (
        f'<g transform="translate({x0} {y})">'
        f'<animateTransform attributeName="transform" type="translate" values="{x0} {y};{x1} {y};{x0} {y}" keyTimes="0;0.5;1" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
        f'<g>{sprite}<animate attributeName="opacity" values="1;0" keyTimes="0;0.5" calcMode="discrete" dur="{dur}" begin="{begin}" repeatCount="indefinite"/></g>'
        f'<g opacity="0" transform="translate({w} 0) scale(-1 1)">{sprite}<animate attributeName="opacity" values="0;1" keyTimes="0;0.5" calcMode="discrete" dur="{dur}" begin="{begin}" repeatCount="indefinite"/></g>'
        f"</g>"
    )


MAIN = {
    "H": "#2B1D14", "S": "#F2C39B", "E": "#1B1B1B", "G": "#22C985", "D": "#179A63",
    "Y": "#FFC23D", "y": "#D9962A", "P": "#4A6FB8", "p": "#34508A", "K": "#F4F6FA", "k": "#AEB8CC",
}
FAR = {
    "H": "#5A3A22", "S": "#E9B48A", "E": "#1B1B1B", "G": "#5AA9FF", "D": "#3B86DA",
    "Y": "#FF7A6B", "y": "#D45A4C", "P": "#3A3F5C", "p": "#2A2E45", "K": "#DDE3EE", "k": "#9AA5BA",
}

# ---------- scenery ----------
TREE = [
    "...GG...",
    "..GGGG..",
    ".GGgGGG.",
    "GGGGGgGG",
    "GgGGGGGG",
    ".GGGGgG.",
    "..GGGG..",
    "...TT...",
    "...TT...",
]
TREE_PAL = {"G": "#1E7A55", "g": "#2FA36F", "T": "#5B4636"}
TREE_PAL_FAR = {"G": "#155640", "g": "#1E7A55", "T": "#3E3228"}

PIN = [
    "..WWW..",
    ".WWWWW.",
    "WWGGGWW",
    "WWGYGWW",
    "WWGGGWW",
    ".WWWWW.",
    "..WWW..",
    "...W...",
]
PIN_PAL = {"W": "#FFFFFF", "G": "#179A63", "Y": "#FFC23D"}

CLOUD = [
    "....WWWW......",
    "..WWWWWWWW.WW.",
    ".WWWWWWWWWWWWW",
    "WWWWWWWWWWWWWW",
]


def stars(n):
    out = []
    for _ in range(n):
        x = random.randrange(10, W - 10)
        y = random.randrange(10, 250)
        s = random.choice([2, 3, 3, 4])
        d = random.uniform(1.8, 4.5)
        b = random.uniform(0, 3)
        lo = random.uniform(0.05, 0.2)
        hi = random.uniform(0.5, 0.9)
        out.append(
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#CFE9FF" opacity="{lo:.2f}">'
            f'<animate attributeName="opacity" values="{lo:.2f};{hi:.2f};{lo:.2f}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></rect>'
        )
    return "".join(out)


def hills():
    out = []
    # far stepped hills (behind ground)
    col = 16
    for x in range(0, W, col):
        import math
        h = 18 + 14 * math.sin(x / 140) + 8 * math.sin(x / 53 + 1)
        h = int(h // 4 * 4)
        out.append(f'<rect x="{x}" y="{296 - h}" width="{col}" height="{h}" fill="#0E2E3A"/>')
    return "".join(out)


def ground():
    out = []
    out.append(f'<rect x="0" y="296" width="{W}" height="44" fill="#103A3B"/>')
    out.append(f'<rect x="0" y="296" width="{W}" height="4" fill="#1A5A4C"/>')
    out.append(f'<rect x="0" y="318" width="{W}" height="22" fill="#134A3F"/>')
    out.append(f'<rect x="0" y="318" width="{W}" height="4" fill="#22805F"/>')
    # grass tufts
    for x in range(6, W, 37):
        out.append(f'<rect x="{x}" y="314" width="4" height="4" fill="#22805F"/><rect x="{x + 4}" y="310" width="4" height="8" fill="#2FA36F"/>')
    # dotted walking path (like the logo)
    for x in range(0, W, 20):
        out.append(f'<rect x="{x}" y="330" width="8" height="4" fill="#3FD69A" opacity="0.55"/>')
    return "".join(out)


def tree_at(x, y_base, pal, px):
    return runs(TREE, pal, px, x, y_base - len(TREE) * px)


def cloud(x, y, px, op, dur, begin):
    cw = len(CLOUD[0]) * px
    body = runs(CLOUD, {"W": "#FFFFFF"}, px, 0, 0)
    return (
        f'<g opacity="{op}"><g transform="translate({x} {y})">{body}'
        f'<animateTransform attributeName="transform" type="translate" values="{x} {y};{-cw} {y}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
        f"</g></g>"
    )


# ---------- compose ----------
FONT = "/System/Library/Fonts/Supplemental/Tahoma Bold.ttf"
TXT = "'Segoe UI', 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', 'Helvetica Neue', Arial, sans-serif"

BANNERS = {
    "org": dict(
        title=("KU Smart", "Walking Tour"), caps="FIND · CHECK · WALK · RECORD",
        line1="날씨와 공기까지 살펴, 오늘 걷기 좋은 길을 찾아 주는 도보 여행 서비스",
        line2="공공데이터 코스 추천 · 날씨·대기질 · 산책 기록 · 주변 병원 안내",
        chip="Konkuk Univ. · Since 2025",
        label="KU Smart Walking Tour: 날씨와 공기까지 살펴 오늘 걷기 좋은 길을 찾아 주는 도보 여행 서비스"),
    "serverless-api": dict(
        title=("Serverless", "API"), caps="SST V3 · LAMBDA · API GATEWAY · DYNAMODB",
        line1="KU Smart Walking Tour를 움직이는 AWS 서버리스 백엔드",
        line2="인증 · 코스 · 사용자 · 날씨·병원 API를 Lambda와 DynamoDB로 운영합니다",
        chip="KU Smart Walking Tour · Backend",
        label="KU Smart Walking Tour Serverless API: AWS 서버리스 백엔드"),
    "application": dict(
        title=("Mobile", "App"), caps="REACT NATIVE · EXPO · NAVER MAP",
        line1="날씨와 공기까지 살펴, 오늘 걷기 좋은 길을 찾아 주는 도보 여행 앱",
        line2="코스 검색 · 코스 따라 걷기 · 내 코스 · 주변 병원 안내 · iOS / Android",
        chip="KU Smart Walking Tour · App",
        label="KU Smart Walking Tour Mobile App: 도보 여행 모바일 앱"),
    "api-server": dict(
        title=("API", "Server"), caps="EXPRESS · SEQUELIZE · POSTGRESQL · DOCKER",
        line1="KU Smart Walking Tour의 첫 번째 Express 백엔드",
        line2="지금 운영 중인 백엔드는 serverless-api로 옮겨졌습니다",
        chip="KU Smart Walking Tour · Legacy",
        label="KU Smart Walking Tour API Server: 초기 Express 백엔드"),
    "2026-2-SWA-term-project": dict(
        title=("Hexagonal", "Refactoring"), caps="AS-IS → TO-BE · PORTS & ADAPTERS",
        line1="KU Smart Walking Tour 서버리스 백엔드를, 기능은 그대로 두고 구조는 새롭게",
        line2="도메인별 Lambda 4개 · data-access Layer 포트·어댑터 · 함수별 IAM",
        chip="SWA 2026-2 · Team T11",
        label="KU Smart Walking Tour 서버리스 아키텍처 리팩터링: 2026-2 소프트웨어아키텍처 T11 텀 프로젝트"),
}


def esc(t):
    return html.escape(t, quote=True)


def chip_width(t):
    return round(28 + sum(15 if ord(ch) > 0x3000 else 8.4 for ch in t))


def make(name, c):
    random.seed(7)
    title1, w1 = pixel_text(c["title"][0], FONT, 13, 4, 330, 84, "#FFFFFF")
    title2, w2 = pixel_text(c["title"][1], FONT, 13, 4, 330 + w1 + 10, 84, "#3FD69A")
    cw = chip_width(c["chip"])
    LOGO = pixel_logo()
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(c['label'])}" shape-rendering="crispEdges">
  <title>{esc(c['label'])}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#061A3A"/>
      <stop offset="1" stop-color="#0A2E4C"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.14" cy="0.45" r="0.32">
      <stop offset="0" stop-color="#22C985" stop-opacity="0.30"/>
      <stop offset="1" stop-color="#22C985" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="8" height="8" patternUnits="userSpaceOnUse">
      <rect width="1" height="1" fill="#FFFFFF" fill-opacity="0.05"/>
    </pattern>
    <clipPath id="round"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  </defs>
  <g clip-path="url(#round)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="{H}" fill="url(#glow)" shape-rendering="auto"/>
    {stars(34)}
    {cloud(1300, 40, 6, 0.10, 70, -10)}
    {cloud(1300, 110, 4, 0.07, 95, -60)}
    {cloud(1300, 200, 5, 0.06, 80, -35)}
    {hills()}
    {tree_at(1080, 296, TREE_PAL_FAR, 4)}{tree_at(1150, 296, TREE_PAL_FAR, 5)}{tree_at(26, 296, TREE_PAL_FAR, 4)}
    {ground()}
    {walker(FAR, 2, 1180, 360, 302, "34s", "-7s")}
    {tree_at(1205, 322, TREE_PAL, 6)}{tree_at(286, 322, TREE_PAL, 4)}
    <g transform="translate(900 268)">
      {runs(PIN, PIN_PAL, 4, 0, 0)}
      <animateTransform attributeName="transform" type="translate" values="900 268;900 260;900 268" keyTimes="0;0.5;1" dur="1.4s" calcMode="discrete" repeatCount="indefinite"/>
    </g>
    {walker(MAIN, 4, 330, 1130, 332, "24s")}
  </g>
  <g shape-rendering="crispEdges">{LOGO}</g>
  <g shape-rendering="crispEdges">{title1}{title2}</g>
  <g font-family="{TXT}" shape-rendering="auto">
    <text x="334" y="176" font-size="22" font-weight="700" fill="#A0FCC6" letter-spacing="2">{esc(c['caps'])}</text>
    <text x="334" y="216" font-size="20" fill="#9AAED3">{esc(c['line1'])}</text>
    <text x="334" y="246" font-size="20" fill="#9AAED3">{esc(c['line2'])}</text>
  </g>
  <g font-family="{TXT}" font-size="15" font-weight="600" shape-rendering="auto">
    <rect x="{1242 - cw}" y="34" width="{cw}" height="34" rx="17" fill="#FFFFFF" fill-opacity="0.08" stroke="#A0FCC6" stroke-opacity="0.35"/>
    <text x="{1242 - cw / 2}" y="56" text-anchor="middle" fill="#A0FCC6">{esc(c['chip'])}</text>
  </g>
</svg>
'''
    path = os.path.join(OUT_DIR, f"{name}.svg")
    open(path, "w").write(svg)
    print(f"{path}: {len(svg)} bytes, title {w1 + 10 + w2}px, chip {cw}px")


for name, c in BANNERS.items():
    make(name, c)
