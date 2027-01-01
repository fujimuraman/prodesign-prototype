"""タブ用・ホーム画面用のアイコンを images/logo.svg の「D の中に P」から作る。
小さい画像ほど線を少し太らせ、影は付けない。使い方: python tools/make_icons.py [出力先]"""
import io, os, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT
svg = open(os.path.join(ROOT, 'images/logo.svg'), encoding='utf-8').read()
D = [re.search(r'id="%s"[^>]*? d="([^"]+)"' % i, svg, re.S).group(1) for i in ('XMLID_73_', 'XMLID_69_')]

def render(page, size, bold, pad, radius):
    """size: 仕上がり, bold: 線の太らせ（SVG 単位）, pad: 余白の割合, radius: 角丸の割合。4倍で描いて縮める"""
    px = size * 4
    page.set_viewport_size({'width': px, 'height': px})
    page.set_content(f'''<body style="margin:0;background:transparent"><svg id="s" width="{px}" height="{px}">
      <defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="50">
        <stop offset="0" stop-color="#621885"/><stop offset=".37" stop-color="#421C86"/><stop offset=".77" stop-color="#271F87"/><stop offset="1" stop-color="#1D2087"/></linearGradient></defs>
      <rect width="{px}" height="{px}" rx="{px*radius}" fill="#fff"/>
      <g id="m" fill="url(#g)" stroke="url(#g)" stroke-width="{bold}" stroke-linejoin="round">{''.join(f'<path d="{d}"/>' for d in D)}</g></svg>''')
    page.evaluate('''([px,pad,bold])=>{const m=document.getElementById('m'),b=m.getBBox(),w=b.width+bold,h=b.height+bold,
      k=px*(1-2*pad)/Math.max(w,h);m.setAttribute('transform',`translate(${px/2},${px/2}) scale(${k}) translate(${-(b.x+b.width/2)},${-(b.y+b.height/2)})`)}''', [px, pad, bold])
    im = Image.open(io.BytesIO(page.screenshot(omit_background=True))).convert('RGBA')
    return im.resize((size, size), Image.LANCZOS)

with sync_playwright() as p:
    b = p.chromium.launch(); page = b.new_page()
    ico = [render(page, 16, 2.0, .02, .12), render(page, 32, 1.1, .04, .12), render(page, 48, .7, .05, .12)]
    os.makedirs(os.path.join(OUT, 'images/icons'), exist_ok=True)
    ico[-1].save(os.path.join(OUT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)], append_images=ico[:-1])
    for name, size in (('icon-192', 192), ('icon-512', 512)):
        render(page, size, .4, .08, .12).save(os.path.join(OUT, f'images/icons/{name}.png'), optimize=True)
    render(page, 180, .4, .12, 0).convert('RGB').save(os.path.join(OUT, 'images/icons/apple-touch-icon.png'), optimize=True)
    b.close()
