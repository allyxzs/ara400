# ARA 400 Orquestra 🎻

**O hub da família ARA 400: agentes locais, privados e especializados.**

![Versão](https://img.shields.io/badge/vers%C3%A3o-1.1.0-ff7aa8?style=flat-square)
![HTML](https://img.shields.io/badge/HTML-single--file-e34f26?style=flat-square&logo=html5&logoColor=white)
![Dependências](https://img.shields.io/badge/depend%C3%AAncias-zero-50d9a0?style=flat-square)
![Idioma](https://img.shields.io/badge/idioma-pt--BR-009c3b?style=flat-square)
![CI](https://github.com/allyxzs/ara400/actions/workflows/ci.yml/badge.svg)

👉 **Use agora:** https://allyxzs.github.io/ara400/

![Demonstração do Orquestra: família completa, busca, filtro social e filtro Python](assets/demo.gif)

## O que é a linha 400

Cada ARA 4xx é um agente especialista em uma tarefa — publicar, organizar, monitorar, planejar, verificar — com um princípio em comum: **rodar perto de você**. Os agentes da família trabalham na sua máquina ou no seu navegador, sem pedir senha, sem login forçado e sem mandar seus arquivos, listas ou código para servidores de terceiros. Você revisa e decide cada ação.

O **Orquestra** é a porta de entrada da família: um catálogo vivo com busca, filtros por categoria e linguagem, e as estatísticas da linha.

![A família completa no catálogo](assets/print-1-familia.png)

## A família catalogada

| Número | Nome | Categoria | Linguagem | Função |
|---|---|---|---|---|
| [401](https://github.com/allyxzs/ara401) | Sentinela | Segurança | HTML | Integridade de arquivos com SHA-256 local |
| [420](https://github.com/allyxzs/ara420) | Studio | Criação | JavaScript | Estúdio visual para posts, stories e convites |
| [421](https://github.com/allyxzs/ara421) | Cloud Publisher | Publicação | JavaScript | Do ZIP ao repositório GitHub pela API |
| [422](https://github.com/allyxzs/ara422) | Social Profile Monitor | Social | HTML | Seguidores × seguidos, análise local sem senha |
| [423](https://github.com/allyxzs/ara423) | Organizador de Documentos | Organização | Python | Sugere nomes e pastas temáticas localmente |
| [424](https://github.com/allyxzs/ara424) | Verificador de Consenso e Fatos | Informação | HTML | Alegações com perspectivas e fontes |
| [426](https://github.com/allyxzs/ara426) | Pulse | Monitoramento | Python | Saúde, latência e histórico de sites e APIs |
| [427](https://github.com/allyxzs/ara427) | Seu dia, em movimento | Organização | HTML | Planejamento pessoal em próximos passos |
| [428](https://github.com/allyxzs/ara428) | Social Signals | Social | HTML | Novos seguidores e curtidas em um painel |
| [429](https://github.com/allyxzs/ara429) | RepoDNA | Engenharia | Python | Identidade e arquitetura do repositório |
| [432](https://github.com/allyxzs/ara432) | Regressa | Engenharia | Python | Plano de testes a partir do git diff |

![Busca por "pulse" encontrando o ARA 426](assets/print-2-busca.png)

![Filtro por linguagem Python: 423, 426, 429 e 432](assets/print-3-python.png)

## Recursos

- 🔍 Busca por nome, número, categoria, linguagem ou função
- 🏷️ Filtros por categoria (chips) e por linguagem
- 📊 Estatísticas da família calculadas do catálogo
- 🎻 Ícones e emblema de regência desenhados em código, identidade própria do Orquestra
- ♿ Acessibilidade: foco visível por teclado, `aria-labels`, resultado anunciado via `aria-live`
- 📱 Responsivo, sem overflow em telas de 390px
- 📄 Um único `index.html`, zero dependências — abra o arquivo e funciona

## Verificação

`verify.py` roda 27 checks headless (Playwright + Chromium): catálogo e números da família (incluindo o 401 Sentinela), busca, filtros, links dos repositórios, acessibilidade, emblema próprio sem sprite da Lia e ausência de overflow no desktop e em 390px.

```bash
python verify.py   # requer Playwright e um Chromium headless
```

## Limites honestos

- O catálogo é mantido à mão a partir dos READMEs reais de cada repositório; ele não consulta a API do GitHub, então um agente novo só aparece aqui quando o catálogo é atualizado.
- As descrições resumem o que cada README promete — o estado real de cada agente está no repositório dele.
- "100% local-first" descreve o princípio da família; agentes que publicam ou consultam a web (como o 421 e o 424) fazem isso de forma explícita e sob seu comando.

---

Feito com 💜 pela família ARA · próximos números entram no catálogo conforme nascem.
