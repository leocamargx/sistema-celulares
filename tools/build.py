"""Monta site/index.html a partir de dados.json + template. Rode: py -3.12 tools/build.py"""
import json, html, urllib.parse, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import gerar_logo as L

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "dados.json").read_text(encoding="utf-8"))
T = (Path(__file__).parent / "index.template.html").read_text(encoding="utf-8")
esc = html.escape

def wa(msg): return f"https://wa.me/{D['whatsapp']}?text=" + urllib.parse.quote(msg)
def logo(uid, cls=""):
    return f'<svg viewBox="60 336 880 300" role="img" aria-label="Sistema Celulares">{L.lockup(uid, reveal_class=cls)}</svg>'

def fone(t): return f"({t[:2]}) {t[2:-4]}-{t[-4:]}"

cards = []
for i, l in enumerate(D["lojas"], 1):
    q = l["endereco"].split(" · ")[0]
    maps = l["maps"] or "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{q}, Campo Limpo Paulista - SP")
    tel = f'<a class="hr" href="tel:+55{l["telefone"]}"><svg><use href="#i-tel"/></svg>{fone(l["telefone"])}</a>' if l.get("telefone") else ""
    hr = f'<span class="hr"><svg><use href="#i-clock"/></svg>{esc(l["horario"])}</span>' if l.get("horario") else ""
    cards.append(f'''      <div class="store" data-r style="--d:{(i-1)*.07:.2f}s">
        <div class="top"><span class="num">{esc(l['nome'])}</span><span class="pin"><svg><use href="#i-pin"/></svg></span></div>
        <h3>{esc(l['bairro'])}</h3>
        <p>{esc(l['endereco'])}<br>Campo Limpo Paulista · SP</p>
        {tel}{hr}
        <a class="go" href="{esc(maps)}" target="_blank" rel="noopener">Ver rota no mapa<svg><use href="#i-arrow"/></svg></a>
      </div>''')

jsonld = {"@context": "https://schema.org", "@type": "ElectronicsStore", "name": "Sistema Celulares",
  "description": "Assistência técnica especializada em Android e iOS e venda de aparelhos novos.",
  "foundingDate": "2009-05", "url": D["dominio"], "telephone": "+55" + D["lojas"][0]["telefone"],
  "areaServed": "Campo Limpo Paulista e região, SP", "sameAs": [D["instagram"]],
  "department": [{"@type": "ElectronicsStore", "name": f"Sistema Celulares {l['bairro']}",
     "address": {"@type": "PostalAddress", "streetAddress": l["endereco"].split(" · ")[0], "addressLocality": "Campo Limpo Paulista", "addressRegion": "SP", "addressCountry": "BR"}, "telephone": "+55" + l["telefone"]} for l in D["lojas"]]}

out = (T.replace("{{LOGO_NAV}}", logo("nav", "draw")).replace("{{LOGO_FOOT}}", logo("ft"))
  .replace("{{WA}}", esc(wa(D["whatsapp_mensagem"])))
  .replace("{{WA_LT}}", esc(wa("Olá! Quero agendar uma coleta pelo leva e traz.")))
  .replace("{{WA_EMP}}", esc(wa("Olá! Tenho uma empresa e quero saber sobre o convênio.")))
  .replace("{{IG}}", esc(D["instagram"])).replace("{{IG_USER}}", esc(D["instagram_usuario"]))
  .replace("{{DOMINIO}}", D["dominio"].rstrip("/")).replace("{{CREDITO}}", esc(D["credito"]))
  .replace("{{LOJAS}}", "\n".join(cards)).replace("{{JSONLD}}", json.dumps(jsonld, ensure_ascii=False)))
assert "{{" not in out, "placeholder sobrando"
(ROOT / "site" / "index.html").write_text(out, encoding="utf-8")
print("site/index.html ok", len(out)//1024, "KB")
