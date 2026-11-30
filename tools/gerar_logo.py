"""Gera a logo da Sistema Celulares em vetor (SVG), recriada do zero.
Texto em Arial Bold convertido em curvas (não depende de fonte instalada)."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "marca"
SITE = Path(__file__).resolve().parent.parent / "site" / "assets"
font = TTFont(r"C:\Windows\Fonts\arialbd.ttf")
gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
UPM = font["head"].unitsPerEm

def text_path(txt, size, x0, baseline, tracking=0.0):
    s = size / UPM
    width = sum(hmtx[cmap[ord(c)]][0] for c in txt) * s + tracking * (len(txt) - 1)
    pen = SVGPathPen(gs)
    x = x0
    for c in txt:
        g = cmap[ord(c)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, baseline)))
        x += hmtx[g][0] * s + tracking
    return pen.getCommands(), width

# ---- lockup em unidades de 1000x1000 (centro 500,486) ----
CX, CY, RX, RY = 500, 486, 420, 128
SIZE = 92                                   # corpo do texto
_, W = text_path("Sistema Celulares", SIZE, 0, 0, -1)
TX = 470 - W / 2                            # texto levemente à esquerda do centro, como no original
TEXT_D, _ = text_path("Sistema Celulares", SIZE, TX, 518, -1)

# arco que "desenha" o swoosh: começa no topo, gira no sentido horário até a esquerda
ARC = (f"M{CX-14},{CY-RY} A{RX},{RY} 0 0 1 {CX+RX},{CY} "
       f"A{RX},{RY} 0 0 1 {CX},{CY+RY} A{RX},{RY} 0 0 1 {CX-RX},{CY+6}")

def lockup(uid, text_fill="#FFFFFF", reveal_class=""):
    return f'''
  <defs>
    <linearGradient id="g{uid}" x1="0.15" y1="0" x2="0.95" y2="1">
      <stop offset="0" stop-color="#FFB46B"/>
      <stop offset="0.45" stop-color="#F7913F"/>
      <stop offset="1" stop-color="#E8691E"/>
    </linearGradient>
    <mask id="cut{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">
      <rect width="1000" height="1000" fill="#fff"/>
      <ellipse cx="{CX-22}" cy="{CY-9}" rx="{RX-6}" ry="{RY-10}" fill="#000"/>
    </mask>
    <mask id="rev{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">
      <path class="{reveal_class}" d="{ARC}" fill="none" stroke="#fff" stroke-width="120" pathLength="1"/>
    </mask>
  </defs>
  <g class="swoosh" mask="url(#rev{uid})">
    <ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" fill="url(#g{uid})" mask="url(#cut{uid})"/>
  </g>
  <path class="wordmark" d="{TEXT_D}" fill="{text_fill}"/>'''

def svg(w, h, body, bg=None, vb=None):
    vb = vb or f"0 0 {w} {h}"
    bgr = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{bgr}{body}\n</svg>\n'

# quadrado (perfil / post): 1080x1080 com fundo preto
(OUT / "logo-quadrada.svg").write_text(svg(1080, 1080, lockup("a"), "#000", "0 0 1000 1000"), encoding="utf-8")
# vertical (story / tela de abertura): 1080x1920, lockup a ~60% da largura
inner = f'<g transform="translate(540 960) scale(0.66) translate(-500 -486)">{lockup("b")}</g>'
(OUT / "logo-story.svg").write_text(svg(1080, 1920, inner, "#000"), encoding="utf-8")
# transparente, recortada justa (para site, papel timbrado, fachada)
(OUT / "logo-transparente.svg").write_text(svg(880, 300, lockup("c"), None, "60 336 880 300"), encoding="utf-8")
(OUT / "logo-transparente-texto-preto.svg").write_text(svg(880, 300, lockup("d", "#111111"), None, "60 336 880 300"), encoding="utf-8")
(SITE / "logo.svg").write_text(svg(880, 300, lockup("s"), None, "60 336 880 300"), encoding="utf-8")
print("ok", round(W))
