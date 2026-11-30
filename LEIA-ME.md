# Sistema Celulares — Landing page

Landing page oficial da Sistema Celulares (assistência técnica Android e iOS, Campo Limpo Paulista, desde 2009).

## O que tem neste pacote

| Pasta | Conteúdo |
|---|---|
| `site/` | O site pronto. É HTML estático: abre em qualquer hospedagem, sem instalar nada. |
| `site/index.html` | A página inteira (estilo, animações e conteúdo num arquivo só). |
| `site/assets/` | Logo em vetor, favicon, ícone de celular e imagem de compartilhamento (`og.png`, 1200x630). |
| `marca/` | Logo recriada em vetor: quadrada 1080x1080, story 1080x1920, transparente (texto branco e texto preto), em SVG e PNG. |
| `dados.json` + `tools/` | Fonte dos dados (WhatsApp, Instagram, endereços) e o gerador do site. |

## Detalhes técnicos

- HTML + CSS + JavaScript puro, sem framework e sem dependências. Só a fonte (Plus Jakarta Sans) vem do Google Fonts.
- Responsivo (celular, tablet, desktop). Sem rolagem lateral no celular.
- Animações: logo que se desenha, celular que "racha e é consertado" em loop, órbita da marca, revelação no scroll, contadores, rota do leva e traz desenhada pela rolagem, luz que segue o mouse, botões magnéticos.
- Respeita "reduzir movimento" do sistema (acessibilidade).
- SEO local: título e descrição, Open Graph (prévia bonita no WhatsApp e Instagram) e dados estruturados schema.org das 5 lojas.
- Todos os botões de contato abrem o WhatsApp com uma mensagem pronta, diferente por seção (orçamento, coleta, convênio). Dá para medir de onde vem cada contato.

## Para editar

Opção simples: edite `site/index.html` direto (textos, telefone, endereços).

Opção recomendada: edite `dados.json` e rode `py tools/build.py` (Python 3 com `fonttools`). O site é regenerado em `site/index.html`.

Site por Leonardo Camargo.
