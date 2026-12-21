"""
Esquema compartilhado de módulos (apostilas) e questões padrão FUNDATEC (IFFar 406/2026).

Cada módulo em APOSTILAS_* segue o dicionário:
{
    "id": str,                   # ex: "ti-01"
    "discipline": str,           # "ti" | "legislacao" | "portugues"
    "discipline_label": str,     # "Conhecimentos Específicos (TI)" | "Legislação" | "Língua Portuguesa"
    "order": int,                # ordem de exibição
    "title": str,                # título claro do módulo
    "subtitle": str,             # resumo curto do escopo no edital
    "priority": str,             # "Alta" | "Média"
    "estimated_minutes": int,    # tempo estimado de leitura ativa
    "edital_items": list[str],   # tópicos exatos do edital cobertos
    "sections": [
        {
            "id": str,           # âncora única dentro do módulo
            "heading": str,      # título da seção
            "body_md": str,      # conteúdo rico em Markdown (parágrafos, listas, tabelas, blocos ```python/sql/bash```)
            "fundatec_trap": str # (opcional) pegadinha clássica da banca FUNDATEC sobre esta seção
        }
    ],
    "quick_review": list[str]    # 5 a 8 bullets de revisão ultrarrápida para véspera
}

Cada questão em QUESTOES_* segue o dicionário:
{
    "id": str,                   # ex: "q-ti-001"
    "discipline": str,           # "ti" | "legislacao" | "portugues"
    "module_id": str,            # id correspondente ao módulo de apostila (ex: "ti-01")
    "topic": str,                # subtópico específico
    "difficulty": str,           # "Fácil" | "Média" | "Difícil"
    "style_tag": str,            # ex: "Estilo FUNDATEC", "Código Python", "Lei Seca", "Afirmações I/II/III"
    "stem": str,                 # enunciado (aceita Markdown e blocos de código ```python ... ```)
    "options": {                 # SEMPRE 4 alternativas (padrão do Edital IFFar p. 55!)
        "A": str,
        "B": str,
        "C": str,
        "D": str,
    },
    "answer": str,               # "A" | "B" | "C" | "D"
    "explanation": str,          # comentário completo explicando a correta e por que as demais estão erradas
}
"""

DISCIPLINES = {
    "ti": {
        "id": "ti",
        "name": "Conhecimentos Específicos (TI)",
        "short_name": "TI / Python",
        "exam_questions": 25,
        "points_per_question": 2.0,
        "min_correct": 5,
        "weight_percent": 50,
    },
    "legislacao": {
        "id": "legislacao",
        "name": "Legislação",
        "short_name": "Legislação",
        "exam_questions": 15,
        "points_per_question": 2.0,
        "min_correct": 2,
        "weight_percent": 30,
    },
    "portugues": {
        "id": "portugues",
        "name": "Língua Portuguesa",
        "short_name": "Português",
        "exam_questions": 10,
        "points_per_question": 2.0,
        "min_correct": 2,
        "weight_percent": 20,
    },
}

EXAM_INFO = {
    "institution": "Instituto Federal Farroupilha (IFFar)",
    "edital": "Edital nº 406/2026 (Rev. 10)",
    "board": "FUNDATEC",
    "role": "Analista de Tecnologia da Informação (Desenvolvedor Python)",
    "level": "TAE — Nível E (Ensino Superior)",
    "exam_date": "2027-01-31",
    "exam_shift": "Domingo — Manhã",
    "exam_city": "Santa Maria/RS",
    "duration_minutes": 210,
    "total_questions": 50,
    "min_total_points": 50.0,
    "target_points": 84.0,
    "key_dates": [
        {"date": "2026-12-22", "label": "Último dia para pagamento do boleto (R$ 120,00)"},
        {"date": "2027-01-05", "label": "Lista preliminar de inscrições homologadas"},
        {"date": "2027-01-15", "label": "Nominata da banca e densidade de inscritos"},
        {"date": "2027-01-22", "label": "Divulgação de data, hora e local de prova"},
        {"date": "2027-01-31", "label": "Aplicação da Prova Teórico-Objetiva (Manhã)"},
        {"date": "2027-02-01", "label": "Gabaritos preliminares e cadernos de questões"},
    ],
}
