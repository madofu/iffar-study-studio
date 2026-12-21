"""Cronograma estruturado de 6 semanas (21/12/2026 a 31/01/2027) e ciclo 50/30/20."""

STUDY_WEEKS = [
    {
        "week": 1,
        "id": "week-1",
        "period": "21/12 a 27/12",
        "phase": "Base + Lei Seca",
        "title": "Fundação de Python 3.10+, CF/88, Lei 8.112 e Diagnóstico FUNDATEC",
        "tasks": [
            {"id": "w1-t1", "discipline": "ti", "module_id": "ti-01", "text": "Ler Apostila TI 01 (Python 3.10+, PEP 8, match/case, async/await, decorators) + 12 questões"},
            {"id": "w1-t2", "discipline": "legislacao", "module_id": "leg-01", "text": "Ler Apostila Legislação 01 (CF/88 arts. 1º–9º, 37–41, 205–214) + lei seca no Planalto"},
            {"id": "w1-t3", "discipline": "legislacao", "module_id": "leg-02", "text": "Iniciar Apostila Legislação 02 (Lei 8.112/90 — provimento, posse, exercício, vacância)"},
            {"id": "w1-t4", "discipline": "portugues", "module_id": "pt-02", "text": "Ler Apostila Português 02 (Fonologia, Ortografia, Hífen e Acentuação) + 10 questões"},
        ],
    },
    {
        "week": 2,
        "id": "week-2",
        "period": "28/12 a 03/01",
        "phase": "Base + Lei Seca",
        "title": "Estruturas de Dados/Big-O, POO/SOLID, Lei 8.112 (PAD) e Leis dos IFs",
        "tasks": [
            {"id": "w2-t1", "discipline": "ti", "module_id": "ti-02", "text": "Ler Apostila TI 02 (Estruturas de Dados, Busca/Ordenação e Big-O em Python) + 10 questões"},
            {"id": "w2-t2", "discipline": "ti", "module_id": "ti-03", "text": "Ler Apostila TI 03 (POO Python, MRO, dataclasses, ABC, SOLID e Padrões GoF) + 10 questões"},
            {"id": "w2-t3", "discipline": "legislacao", "module_id": "leg-03", "text": "Concluir Lei 8.112 (PAD/penalidades) e ler Apostila Legislação 03 (Lei 11.892 e Lei 11.091 atualizada)"},
            {"id": "w2-t4", "discipline": "portugues", "module_id": "pt-03", "text": "Ler Apostila Português 03 (Morfologia, Classes de Palavras e Vozes Verbais) + questões"},
        ],
    },
    {
        "week": 3,
        "id": "week-3",
        "period": "04/01 a 10/01",
        "phase": "Base + Lei Seca",
        "title": "Web/APIs (Django, Flask, FastAPI), Ética, Improbidade e Processo Adm.",
        "tasks": [
            {"id": "w3-t1", "discipline": "ti", "module_id": "ti-04", "text": "Ler Apostila TI 04 (Django, Flask, FastAPI, Pydantic, HTTP, REST, GraphQL, Front-end) + 12 questões"},
            {"id": "w3-t2", "discipline": "legislacao", "module_id": "leg-04", "text": "Ler Apostila Legislação 04 (Decreto 1.171, Lei 8.429 pós-2021 e Lei 14.540/2023) + questões"},
            {"id": "w3-t3", "discipline": "legislacao", "module_id": "leg-05", "text": "Ler Apostila Legislação 05 (Lei 9.784/99 e LDB Lei 9.394/96) + questões"},
            {"id": "w3-t4", "discipline": "ti", "module_id": "", "text": "Realizar Simulado Completo #1 (50 questões em 3h30) no domingo 10/01 e revisar erros"},
        ],
    },
    {
        "week": 4,
        "id": "week-4",
        "period": "11/01 a 17/01",
        "phase": "Fechamento + Bateria",
        "title": "Banco de Dados/SQL/ORM, Engenharia de Software/UML/Git e Normas IFFar",
        "tasks": [
            {"id": "w4-t1", "discipline": "ti", "module_id": "ti-05", "text": "Ler Apostila TI 05 (MER, Normalização, SQL, ACID, SQLAlchemy/Django ORM, NoSQL) + 12 questões"},
            {"id": "w4-t2", "discipline": "ti", "module_id": "ti-06", "text": "Ler Apostila TI 06 (Requisitos, UML, unittest/pytest, Git, Scrum e Kanban) + 10 questões"},
            {"id": "w4-t3", "discipline": "legislacao", "module_id": "leg-06", "text": "Ler Apostila Legislação 06 (PDI IFFar 2019–2026 e Regimento Geral CONSUP 022/2016) + questões"},
            {"id": "w4-t4", "discipline": "portugues", "module_id": "pt-04", "text": "Ler Apostila Português 04 (Sintaxe, Regência, Crase, Concordância e Pontuação) + 12 questões"},
        ],
    },
    {
        "week": 5,
        "id": "week-5",
        "period": "18/01 a 24/01",
        "phase": "Fechamento + Bateria",
        "title": "Segurança/OWASP/LGPD, Linux/Docker/Nginx/CI-CD e Interpretação FUNDATEC",
        "tasks": [
            {"id": "w5-t1", "discipline": "ti", "module_id": "ti-07", "text": "Ler Apostila TI 07 (JWT, OAuth2, RBAC, OWASP Top 10 e LGPD para devs) + 10 questões"},
            {"id": "w5-t2", "discipline": "ti", "module_id": "ti-08", "text": "Ler Apostila TI 08 (Linux, Shell Script, WSGI/ASGI, Nginx, Docker, CI/CD, Monitoramento) + 10 questões"},
            {"id": "w5-t3", "discipline": "portugues", "module_id": "pt-01", "text": "Ler Apostila Português 01 (Interpretação, Implícitos, Gêneros/Tipos e Coesão/Nexos) + questões"},
            {"id": "w5-t4", "discipline": "ti", "module_id": "", "text": "Conferir local de prova (22/01) e fazer Simulado Completo #2 (50 questões em 3h30) em 24/01"},
        ],
    },
    {
        "week": 6,
        "id": "week-6",
        "period": "25/01 a 30/01",
        "phase": "Reta Final",
        "title": "Revisão Cirúrgica, Caderno de Erros, Lei Seca e Simulado Final",
        "tasks": [
            {"id": "w6-t1", "discipline": "ti", "module_id": "", "text": "Zerar o Caderno de Erros de TI/Python e revisar os resumos rápidos das 8 apostilas"},
            {"id": "w6-t2", "discipline": "legislacao", "module_id": "", "text": "Maratona final de prazos, quóruns, vedações e artigos mais cobrados das 11 normas"},
            {"id": "w6-t3", "discipline": "portugues", "module_id": "", "text": "Revisar conectivos, crase, regência, pontuação e refazer questões erradas de Português"},
            {"id": "w6-t4", "discipline": "ti", "module_id": "", "text": "Realizar Simulado Completo #3 (até quinta 28/01), descansar na tarde de sábado e separar material"},
        ],
    },
]

CYCLE_BLOCKS = [
    {"step": 1, "discipline": "ti", "label": "TI / Python"},
    {"step": 2, "discipline": "legislacao", "label": "Legislação"},
    {"step": 3, "discipline": "ti", "label": "TI / Python"},
    {"step": 4, "discipline": "portugues", "label": "Português"},
    {"step": 5, "discipline": "ti", "label": "TI / Python"},
    {"step": 6, "discipline": "legislacao", "label": "Legislação"},
    {"step": 7, "discipline": "ti", "label": "TI / Python"},
    {"step": 8, "discipline": "legislacao", "label": "Legislação"},
    {"step": 9, "discipline": "ti", "label": "TI / Python"},
    {"step": 10, "discipline": "portugues", "label": "Português"},
]
