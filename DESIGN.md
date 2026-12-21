# DESIGN.md — IFFar Study Studio

## Modo de Superfície
- **Operate + Read:** Workspace operacional para gestão diária de foco/questões/simulados combinado com leitor editorial de longa permanência para apostilas técnicas e jurídicas.

## Direção Estética (Editorial Técnico-Acadêmico)
- **Identidade:** Inspirada na precisão de documentação técnica e na identidade institucional dos Institutos Federais (verde-esmeralda profundo `#0F766E`), sem excessos decorativos, sem gradientes clichês e sem estética de template SaaS genérico.
- **Tema Claro (Padrão para escritório/dia):** Canvas papel-frio `#F7F8FA`, superfícies `#FFFFFF`, tinta `#111827`, texto secundário `#475569`, bordas sutis `#E2E8F0`.
- **Tema Escuro (Alternável para estudo noturno em casa):** Canvas `#0D1117`, superfícies `#161B22`, texto `#F0F6FC`, secundário `#9BA7B4`, bordas `#26303D`.

## Paleta Semântica (3 Camadas)
- **Primária (IFFar / Ações Principais):** `#0F766E` (hover `#0D635C`, tint `#F0FDFA`)
- **TI / Python:** `#1D4ED8` (tint `#EFF6FF`)
- **Legislação:** `#B45309` (tint `#FEF3C7`)
- **Português:** `#6D28D9` (tint `#F5F3FF`)
- **Semânticas:** Sucesso `#15803D`, Alerta `#B45309`, Erro `#B91C1C`.

## Tipografia
- **Títulos e UI:** `IBM Plex Sans` (500, 600, 700)
- **Corpo e Leitura Editorial:** `Source Sans 3` (400, 500, 600) — medida de leitura `68ch`, `line-height: 1.68`
- **Código, Cronômetros e Métricas:** `JetBrains Mono` (400, 500, 600) com `font-variant-numeric: tabular-nums`

## Regras de Acabamento (Craft Floor)
- Ícones vetoriais SVG consistentes (traço 1.75px); **zero emojis** na UI.
- **Sem** eyebrows ALL-CAPS acima de títulos, **sem** bordas grossas laterais coloridas (`border-left > 1px`), **sem** cards aninhados, **sem** texto em gradiente.
- Estados explícitos de loading, empty, error, hover, active, disabled e `:focus-visible`.
- Respeito obrigatório a `@media (prefers-reduced-motion: reduce)`.
- Responsividade verificada em `1440×900` e `390×844` com zero overflow horizontal.
