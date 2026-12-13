# Homologação · novo site Lupiani Imóveis

Branch de desenvolvimento do redesign. **Não afeta o site em produção**: o GitHub Pages publica só a branch `main`.

- `prototipo/` · protótipo navegável das propostas A, B e C (abra `index.html` por um servidor local; ele carrega `catalogo.json`).
- `prototipo/catalogo.json` · os 132 imóveis (9 lançamentos + 123 prontos do SIGAVI) unificados, com URL amigável para cada um.
- `prototipo/img/` · as 71 fotos que estavam em base64 no `index.html`, convertidas para WebP em 480 e 960 px.
- `prototipo/lupi/` · arte oficial do Lupi enviada por Lupiani (sem alterações; o avatar é só um enquadramento do rosto).
- `prototipo/logo/` · logotipo oficial do kit Di Barbosa, redimensionado, sem alterações.
- `redirecionamentos.json` · links antigos `#imovel/<id>` para as novas URLs.
- `ferramentas/gerar_catalogo.py` · gera o catálogo e confere a integridade (132 registros, sem ids ou URLs repetidos).
- `capturas/` · telas em desktop (1366 px) e celular (390 px) de cada proposta.

Versão em produção preservada: commit `e6fe626` da branch `main` (será marcada com a tag `site-v1-producao` antes da publicação).
