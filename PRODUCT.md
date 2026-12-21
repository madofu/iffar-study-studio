# PRODUCT.md — IFFar Study Studio

## Contexto e Público
- **Produto:** Plataforma local de estudos focada 100% no Concurso Público do Instituto Federal Farroupilha (IFFar — Edital nº 406/2026, Banca FUNDATEC), Cargo 2: Analista de Tecnologia da Informação (Desenvolvedor Python).
- **Usuário:** Matheus, profissional de TI que estuda pelo menos **2 horas por dia** em horários flexíveis entre o trabalho e casa até a prova em **31/01/2027 (domingo, manhã — Santa Maria/RS)**.
- **Objetivo Principal:** Centralizar tempo diário de estudo (meta 120 min/dia), leitura de apostilas completas e objetivas de 100% do edital, resolução de questões padrão FUNDATEC (4 alternativas, gabarito comentado) e simulados cronometrados com cálculo oficial (`DPO = 2 × (CG + CE)`).

## Pilares Funcionais
1. **Painel & Cronômetro de Estudo:** Meta diária configurável (padrão 2h), cronômetro persistente (Livre / Pomodoro 50-10 / 25-5), registro manual de horas, contagem regressiva real para 31/01/2027, sequência de dias (streak), gráficos de consistência (14 dias) e desempenho por disciplina.
2. **Apostilas Completas (18 módulos):** 8 módulos de TI/Python + 6 módulos de Legislação (11 normativos) + 4 módulos de Língua Portuguesa, com busca instantânea, TOC, blocos de código formatados, destaques de "Pegadinha FUNDATEC", marcação de concluído/revisado e atalho direto para o cronômetro e questões do módulo.
3. **Banco de Questões (150 questões FUNDATEC):** 75 TI + 45 Legislação + 30 Português, 4 alternativas (A–D), eliminação (riscar alternativa), gabarito comentado completo, filtros combináveis e Caderno de Erros automático.
4. **Simulado Oficial & Mini-Simulado:** Prova cronometrada (50 questões em 3h30 ou 20 questões em 1h20), grade de respostas, nota oficial `DPO = 2 × (CG + CE)` e verificação das regras eliminatórias do edital.
5. **Plano de 6 Semanas + Portabilidade Trabalho ↔ Casa:** Checklist semanal/edital salvo em SQLite + exportação/importação de progresso em JSON com 1 clique.

## Restrições
- 100% gratuito, local e open source (Python FastAPI + SQLite + HTML/CSS/JS moderno).
- Sem dependências pagas ou contas externas.
