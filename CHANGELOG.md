# Changelog

## Catálogo 400–999 — 2026-12-16

- O Orquestra passa a catalogar as famílias ARA 400 a 999: **598 agentes**
  (401–999), 14 categorias e 7 linguagens (incluindo "a confirmar" do 517).
  Entraram os 499 agentes de 500–999: Domínio (5xx, 99), Automação (6xx, 100),
  Engenharia (7xx, +100), Criação & Mídia (8xx, 100) e Inteligência &
  Pesquisa (9xx, 100), com nome e função lidos dos READMEs reais e linguagem
  detectada no repositório de cada agente.
- Pré-existentes sem pasta local conferidos nos repositórios públicos:
  510 Voice Operations (JavaScript), 516 Pesquisa Web (Python),
  518 World Builder (JavaScript), 519 Casa Inteligente (TypeScript),
  520 Inbox Zero (JavaScript), 700 Publicação Segura (Python),
  701 Auto Tester (Python) e 702 Web Performance (TypeScript).
- **515** segue como lacuna honesta: repositório privado antigo, sem dados
  públicos — nenhum nome ou função inventados. O **517** Analista de Dados,
  também privado, entra só com o nome do inventário da família e linguagem
  "a confirmar".
- `assets/grafico.svg` regenerado como mapa das seis famílias;
  `verify.py` atualizado para os novos números (598 agentes, 14 categorias).
- `assets/demo.gif` e prints **defasados** (ainda mostram os 99 da linha
  400): sem navegador headless local nesta atualização para regenerar.

## Catálogo 463 — 2026-12-14

- Entrada 463 Dublê adicionada ao catálogo (99 agentes, 10 categorias,
  6 linguagens): servidor mock local de APIs com gravação e replay
  (Rust, Engenharia, porta 4630), com slogan. O número que tinha ficado
  livre na sequência foi preenchido — agora são 401–499 sem buraco.
- `assets/grafico.svg` regenerado para os 99 agentes; README e verify.py
  atualizados para os novos números (Engenharia 59, Rust 11).

## Catálogo 471–499 — 2026-12-14

- Entradas 471–499 adicionadas ao catálogo (98 agentes, 10 categorias,
  6 linguagens; o 463 continua livre e sem entrada): a leva de utilidades
  locais 471 Vigia de Senhas, 472 Cofre de Notas, 473 LimpaMetadados,
  474 Conversor Universal, 475 Azulejo, 476 Analista CSV, 477 Foco,
  478 Hábitos, 479 Juros, 480 Teclado, 481 Contraste, 482 Compressor,
  483 Extrator, 484 Ditado, 485 ArrumaDownloads, 486 Backup Local,
  487 Bateria, 488 Roleta Gerador de Senhas, 489 Validador BR, 490 Roteiro,
  491 Receituário, 492 Treino, 493 Flashcards, 494 Leitor RSS,
  495 Diagramador, 496 Analista de Logs, 497 Bancada Testador de API,
  498 Tipografia e 499 Arquivista Web, com slogans e portas.
- Duas categorias novas, Utilidades e Casa e vida; as demais entradas
  reaproveitam Segurança, Organização, Criação, Informação,
  Monitoramento e Engenharia.
- `assets/grafico.svg` estendido para os 98 agentes; README e verify.py
  atualizados para os novos números.

## Catálogo 434–462, 464–470 — 2026-12-14

- Entradas 434–462 e 464–470 adicionadas ao catálogo (69 agentes,
  8 categorias, 6 linguagens; o 463 ficou livre e não tem entrada):
  434 Bússola, 435 Prisma, 436 Encanamento, 437 Alfândega, 438 Sonda, 439 Arquivo, 440 Lupa, 441 Teia, 442 Fila, 443 Forja, 444 Farol, 445 Costura, 446 Moinho, 447 Ponteiro, 448 Coral, 449 Trena, 450 Cúpula, 451 Antena, 452 Roda, 453 Caderno, 454 Peneira, 455 Turno, 456 Chaveiro, 457 Espelho, 458 Trama, 459 Poço, 460 Muralha, 461 Selo, 462 Âncora, 464 Laço, 465 Fuso, 466 Grafia, 467 Protocolo, 468 Consulta, 469 Alicerce, 470 Timão, com slogans e portas.
- `assets/grafico.svg` regenerado para os 69 agentes; README e verify.py
  atualizados para os novos números.

## Catálogo 413–419, 425, 430, 431, 433 — 2026-12-14

- Entradas 413–419, 425, 430, 431 e 433 adicionadas ao catálogo
  (33 agentes, 8 categorias, 6 linguagens): 413 Eco, 414 Trilho,
  415 Interruptor, 416 Passaporte, 417 Molde, 418 Sino, 419 Adega,
  425 Tremor, 430 Metrô, 431 Vinil e 433 Inventário, com slogans e portas.
- `assets/grafico.svg` regenerado para os 33 agentes; README e verify.py
  atualizados para os novos números.

## Catálogo 401–412 — 2026-12-14

- Entradas 401–412 adicionadas ao catálogo (22 agentes, 8 categorias,
  6 linguagens): 401 Sentinela (integridade de arquivos, HTML) e a leva
  dev local 402 Lastro, 403 Cobertura Viva, 404 Desbaste, 405 DocViva,
  406 Ponte, 407 Fôlego, 408 Contrato, 409 Ambiente, 410 Acessa,
  411 Cofre e 412 Ritmo, com slogans e portas.
- `assets/grafico.svg` regenerado para os 22 agentes; README e verify.py
  atualizados para os novos números.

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
