# Changelog

## Padronização — 2026-12-14

- LICENSE MIT completa (Copyright (c) 2026 allyxzs).
- `.gitattributes` (HTML principal; Python é ferramenta de verificação) e
  `.gitignore`.
- `assets/grafico.svg`: mapa do catálogo (hub → 7 categorias → 10 agentes),
  referenciado no README.
- README reorganizado: GIF no topo logo após título/slogan, como rodar,
  privacidade, testes (verify.py local × smoke no CI), estrutura e licença.
- CI fixado em `ubuntu-24.04` (smoke + `py_compile`, sem Playwright).
- `index.html` continua na raiz; publicação no GitHub Pages inalterada.

## 1.0.0 — 2026-12-14

- Lançamento do ARA 400 Orquestra, hub da família ARA 400.
- Catálogo com os 10 agentes existentes (420, 421, 422, 423, 424, 426,
  427, 428, 429, 432), catalogados a partir dos READMEs reais.
- Busca, filtros por categoria e linguagem, estatísticas da família.
- Lia em pixel art 16×16, ícones desenhados em código, acessibilidade
  (foco visível, aria-labels, aria-live) e layout responsivo.
- verify.py com 25 checks headless, demo.gif e 3 prints reais.
