# IFFar Study Studio — Analista de TI (Desenvolvedor Python)

Plataforma completa de estudos focada 100% no **Concurso Público do Instituto Federal Farroupilha (IFFar — Edital nº 406/2026, Banca FUNDATEC)** para o cargo de **Analista de Tecnologia da Informação (Desenvolvedor Python)**.

## Recursos incluídos
- **Painel Inicial em Blocos:** contagem regressiva para `31/01/2027`, meta diária configurável (padrão 2h), cronômetro persistente (Livre / 50m / 25m), gráfico de 14 dias e mapa clicável das 18 apostilas.
- **18 Apostilas Completas (83 seções):** 8 de TI/Python + 6 de Legislação (todos os 11 normativos atualizados, incluindo Leis `14.230/21`, `14.540/23`, `14.695/23` e `15.141/25`) + 4 de Língua Portuguesa (padrão FUNDATEC), com modo leitura em largura total, destaque de sintaxe, pegadinhas da banca e resumo de véspera.
- **150 Questões Inéditas Comentadas (4 alternativas A–D):** 75 TI/Python + 45 Legislação + 30 Português, com filtros, eliminação de alternativas e Caderno de Erros.
- **Simulado Oficial Cronometrado:** 50 questões (`25 TI + 15 Leg + 10 Port`) em 3h30min com fórmula oficial `DPO = 2 × (CG + CE)` e validação dos mínimos eliminatórios.
- **Tema Claro e Tema Escuro** em 1 clique.

## Deploy na Vercel + Neon Postgres
Este repositório roda o backend FastAPI como Vercel Function (`api/index.py`, região `gru1` São Paulo) conectado ao banco dedicado `iffar_study` na Neon Postgres (`DATABASE_URL`), sincronizando tempo de estudo, apostilas, último ponto lido ("Continuar de onde parei"), questões, simulados e plano entre trabalho, casa e celular.

## Execução local (FastAPI + SQLite)
```bash
python build_static_bundle.py
python -m uvicorn app:app --host 127.0.0.1 --port 8765
```
Acesse `http://127.0.0.1:8765`.
