"""Favicon, ícone Apple e imagem de compartilhamento (og.png)."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import gerar_logo as L
A = Path(__file__).resolve().parent.parent / "site" / "assets"
TMP = Path(__file__).resolve().parent / "_tmp"; TMP.mkdir(exist_ok=True)
fav = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFB46B"/><stop offset="1" stop-color="#E8691E"/></linearGradient></defs>
<rect width="64" height="64" rx="14" fill="#0A0A0A"/><g transform="rotate(-18 32 32)"><path d="M14 23 A22 9 0 1 1 9 33" fill="none" stroke="url(#g)" stroke-width="4.5" stroke-linecap="round"/></g>
<text x="32" y="43" text-anchor="middle" font-family="Arial" font-weight="700" font-size="32" fill="#fff">S</text></svg>'''
(A / "favicon.svg").write_text(fav, encoding="utf-8")
(TMP / "apple.html").write_text(f'<html><body style="margin:0;background:#0A0A0A">{fav.replace("<svg ", "<svg width=180 height=180 ")}</body></html>', encoding="utf-8")
og = f'''<html><body style="margin:0;width:1200px;height:630px;overflow:hidden;background:#0A0A0A;font-family:Arial">
<div style="position:absolute;inset:0;background:radial-gradient(60% 70% at 50% 45%,rgba(247,145,63,.22),transparent 70%)"></div>
<svg style="position:absolute;left:190px;top:90px" width="820" height="280" viewBox="60 336 880 300">{L.lockup("og")}</svg>
<div style="position:absolute;left:0;right:0;top:420px;text-align:center;color:#F4F2EF;font-size:38px;font-weight:700;letter-spacing:-1px">Assistência técnica Android e iPhone</div>
<div style="position:absolute;left:0;right:0;top:478px;text-align:center;color:#A19C96;font-size:28px">Campo Limpo Paulista · 5 lojas · Desde 2009</div></body></html>'''
(TMP / "og.html").write_text(og, encoding="utf-8")
E = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
for name, w, h, out in [("apple.html", 180, 180, "apple-touch-icon.png"), ("og.html", 1200, 630, "og.png")]:
    subprocess.run([E, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}", f"--screenshot={A / out}", (TMP / name).as_uri()], capture_output=True)
# logos com fundo transparente em PNG (para a equipe de marketing)
M = A.parent.parent / "marca"
for svgname in ["logo-transparente.svg", "logo-transparente-texto-preto.svg"]:
    page = TMP / (svgname + ".html")
    page.write_text(f'<html><body style="margin:0;background:transparent"><img src="{(M / svgname).as_uri()}" width="1760" height="600"></body></html>', encoding="utf-8")
    subprocess.run([E, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", "--window-size=1760,600", f"--screenshot={M / svgname.replace('.svg', '.png')}", page.as_uri()], capture_output=True)
print("extras ok")
