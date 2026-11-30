#!/bin/sh
# Regenera o site, salva no GitHub e atualiza o link da prévia.
# Uso (Git Bash, na pasta do projeto): sh tools/publicar.sh "mensagem do commit"
set -e
cd "$(dirname "$0")/.."
py -3.12 tools/build.py
rm -rf tools/__pycache__
git add -A
git commit -m "${1:-Atualiza o site}" || echo "nada novo para salvar"
git push origin main
git push origin "$(git subtree split --prefix site main)":refs/heads/gh-pages --force
echo "Publicado: https://leocamargx.github.io/sistema-celulares/ (leva cerca de 1 minuto para aparecer)"
