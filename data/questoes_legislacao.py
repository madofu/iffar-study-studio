"""Banco com 45 questões inéditas de Legislação — Padrão FUNDATEC (Concurso IFFar Edital nº 406/2026).

Distribuição equilibrada pelos 6 módulos de Legislação (7 a 8 questões por módulo):
- leg-01 (CF/88 — Arts. 1º–9º, 37–41, 205–214): 8 questões (q-leg-001 a q-leg-008)
- leg-02 (Lei nº 8.112/1990 — RJU): 8 questões (q-leg-009 a q-leg-016)
- leg-03 (Lei nº 11.892/2008 & Lei nº 11.091/2005 atualizada): 8 questões (q-leg-017 a q-leg-024)
- leg-04 (Decreto nº 1.171/1994, Lei nº 8.429/1992 pós-2021 e Lei nº 14.540/2023): 7 questões (q-leg-025 a q-leg-031)
- leg-05 (Lei nº 9.784/1999 & LDB Lei nº 9.394/1996): 7 questões (q-leg-032 a q-leg-038)
- leg-06 (PDI IFFar 2019–2026 & Regimento Geral — Resolução CONSUP nº 022/2016): 7 questões (q-leg-039 a q-leg-045)
"""

from __future__ import annotations

QUESTOES_LEGISLACAO = [
    # =========================================================================
    # MÓDULO LEG-01 — CONSTITUIÇÃO FEDERAL DE 1988 (8 QUESTÕES)
    # =========================================================================
    {
        "id": "q-leg-001",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Princípios Fundamentais (Arts. 1º a 4º)",
        "difficulty": "Fácil",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Considerando os Princípios Fundamentais da Constituição Federal de 1988 (arts. 1º a 4º), "
            "analise as assertivas a seguir:\n\n"
            "I. A dignidade da pessoa humana e o pluralismo político constituem fundamentos da República Federativa do Brasil.\n"
            "II. Erradicar a pobreza e a marginalização e reduzir as desigualdades sociais e regionais constituem objetivos fundamentais da República.\n"
            "III. A prevalência dos direitos humanos e a autodeterminação dos povos integram o rol de fundamentos expressos no art. 1º da Constituição.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. "
            "A assertiva **I** está correta (art. 1º, III e V, CF/88 — fundamentos: soberania, cidadania, dignidade da pessoa humana, valores sociais do trabalho e da livre iniciativa e pluralismo político). "
            "A assertiva **II** está correta (art. 3º, III, CF/88 — atenção à literalidade: *erradicar* a pobreza e a marginalização e *reduzir* as desigualdades sociais e regionais). "
            "A assertiva **III** está incorreta porque prevalência dos direitos humanos e autodeterminação dos povos são princípios que regem a República nas suas **relações internacionais** (art. 4º, II e III), e não fundamentos do art. 1º."
        ),
    },
    {
        "id": "q-leg-002",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Direitos e Garantias Fundamentais (Art. 5º)",
        "difficulty": "Média",
        "style_tag": "Lei Seca",
        "stem": (
            "Sobre os direitos e deveres individuais e coletivos previstos no art. 5º da Constituição Federal de 1988, "
            "assinale a alternativa **correta**."
        ),
        "options": {
            "A": "As associações só poderão ter suas atividades suspensas por decisão judicial transitada em julgado.",
            "B": "Todos podem reunir-se pacificamente, sem armas, em locais abertos ao público, mediante prévia autorização da autoridade competente.",
            "C": "A prática do racismo constitui crime inafiançável e imprescritível, sujeito à pena de reclusão, nos termos da lei.",
            "D": "Os tratados e convenções internacionais sobre direitos humanos equivalem às emendas constitucionais quando aprovados em turno único por três quintos de cada Casa do Congresso Nacional.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (art. 5º, XLII, CF/88 — racismo e ação de grupos armados são inafiançáveis e imprescritíveis). "
            "**A está incorreta:** conforme o art. 5º, XIX, apenas a **dissolução compulsória** exige trânsito em julgado; a **suspensão** de atividades exige decisão judicial, sem necessidade de trânsito em julgado. "
            "**B está incorreta:** o art. 5º, XVI, dispensa autorização, exigindo apenas **prévio aviso** à autoridade competente. "
            "**D está incorreta:** o art. 5º, § 3º, exige aprovação em **dois turnos** (não turno único), por 3/5 dos votos em cada Casa."
        ),
    },
    {
        "id": "q-leg-003",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Direitos Sociais, Trabalhistas e Sindicais (Arts. 6º ao 9º)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": (
            "À luz dos arts. 6º ao 9º da Constituição Federal de 1988, assinale a alternativa **INCORRETA**."
        ),
        "options": {
            "A": "São direitos sociais expressos no art. 6º a educação, a saúde, a alimentação, o trabalho, a moradia, o transporte, o lazer, a segurança, a previdência social, a proteção à maternidade e à infância e a assistência aos desamparados.",
            "B": "É proibido o trabalho noturno, perigoso ou insalubre a menores de dezoito anos e de qualquer trabalho a menores de dezesseis anos, salvo na condição de aprendiz, a partir de quatorze anos.",
            "C": "É vedada a criação de mais de uma organização sindical, em qualquer grau, representativa de categoria profissional ou econômica, na mesma base territorial, que não poderá ser inferior à área de um Município.",
            "D": "É obrigatória a filiação do trabalhador ao sindicato de sua categoria profissional para que possa usufruir das conquistas obtidas em convenção coletiva de trabalho.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (incorreta). O art. 8º, V, da CF/88 estabelece expressamente que **ninguém será obrigado a filiar-se ou a manter-se filiado a sindicato** (liberdade sindical negativa). "
            "**A está correta** (art. 6º, *caput*, CF/88). "
            "**B está correta** (art. 7º, XXXIII, CF/88). "
            "**C está correta** (art. 8º, II, CF/88 — princípio da unicidade sindical)."
        ),
    },
    {
        "id": "q-leg-004",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Administração Pública, Concursos e Cargos (Art. 37)",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "Em conformidade com o art. 37 da Constituição Federal de 1988, sobre o acesso a cargos, empregos e "
            "funções na Administração Pública, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "As funções de confiança devem ser exercidas exclusivamente por servidores ocupantes de cargo efetivo, destinando-se apenas às atribuições de direção, chefia e assessoramento.",
            "B": "O prazo de validade do concurso público será de dois anos fixos, improrrogável, salvo autorização expressa do Congresso Nacional.",
            "C": "Os cargos em comissão são de livre nomeação e exoneração e só podem ser ocupados por servidores de carreira concursados.",
            "D": "O acesso a cargos, empregos e funções públicas é privativo de brasileiros natos, sendo vedada a investidura de estrangeiros mesmo mediante lei.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A** (reprodução literal do art. 37, V, da CF/88). "
            "**B está incorreta:** o art. 37, III, prevê validade de **até dois anos**, prorrogável **uma vez, por igual período**. "
            "**C está incorreta:** os cargos em comissão devem ser preenchidos por servidores de carreira nos casos, condições e **percentuais mínimos** previstos em lei, não exclusivamente por concursados (art. 37, V). "
            "**D está incorreta:** o art. 37, I, garante acessibilidade aos brasileiros e também aos **estrangeiros, na forma da lei**."
        ),
    },
    {
        "id": "q-leg-005",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Acumulação de Cargos e Responsabilidade Civil (Art. 37, XVI e § 6º)",
        "difficulty": "Média",
        "style_tag": "Caso Prático",
        "stem": (
            "Um Analista de Tecnologia da Informação recém-empossado no IFFar (cargo técnico de nível superior) "
            "consulta a gestão de pessoas sobre acumulação remunerada de cargos públicos e responsabilidade civil por "
            "danos causados a terceiros. Com base no art. 37 da CF/88, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "O servidor poderá acumular seu cargo técnico de Analista de TI com outro cargo técnico em prefeitura municipal, desde que haja compatibilidade de horários.",
            "B": "A autarquia federal só responderá civilmente por danos causados por seus agentes a terceiros se restar comprovado o dolo ou a culpa do servidor causador do dano.",
            "C": "O servidor poderá acumular seu cargo técnico de Analista de TI com um cargo público de professor, havendo compatibilidade de horários e observado o teto remuneratório constitucional.",
            "D": "A ação regressiva da Administração contra o servidor responsável pelo dano prescinde de comprovação de dolo ou culpa, pois também segue a teoria da responsabilidade objetiva.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (art. 37, XVI, *b*, CF/88 — permite a acumulação remunerada de **um cargo de professor com outro técnico ou científico**, havendo compatibilidade de horários e respeitado o teto do inc. XI). "
            "**A está incorreta:** é vedada a acumulação de dois cargos técnicos (a Constituição só permite 2 de professor, 1 de professor + 1 técnico/científico, ou 2 privativos de profissionais de saúde). "
            "**B está incorreta:** a responsabilidade civil do Estado e de autarquias é **objetiva** (independe de dolo ou culpa — art. 37, § 6º). "
            "**D está incorreta:** o direito de regresso contra o agente exige comprovação de **dolo ou culpa** (responsabilidade subjetiva — art. 37, § 6º, parte final)."
        ),
    },
    {
        "id": "q-leg-006",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Mandato Eletivo e Estabilidade do Servidor (Arts. 38 e 41)",
        "difficulty": "Difícil",
        "style_tag": "Pegadinha de Prazo",
        "stem": (
            "Acerca do servidor público em exercício de mandato eletivo (art. 38) e das regras constitucionais de "
            "estabilidade e perda do cargo (art. 41) da CF/88, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "Investido no mandato de Deputado Estadual, o servidor público federal será afastado de seu cargo efetivo, sendo-lhe facultado optar pela sua remuneração.",
            "B": "Extinto o cargo ou declarada a sua desnecessidade, o servidor estável ficará em disponibilidade, com remuneração integral, até seu adequado aproveitamento em outro cargo.",
            "C": "Invalidada por sentença judicial a demissão do servidor estável, será ele reintegrado, e o eventual ocupante da vaga, se estável, reconduzido ao cargo de origem, sem direito a indenização, aproveitado em outro cargo ou posto em disponibilidade com remuneração proporcional ao tempo de serviço.",
            "D": "A perda do cargo do servidor público estável mediante procedimento de avaliação periódica de desempenho depende de regulamentação por lei ordinária federal, assegurada ampla defesa.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (literalidade do art. 41, § 2º, da CF/88). "
            "**A está incorreta:** conforme art. 38, I, em mandato federal, estadual ou distrital o servidor fica afastado **sem direito de opção pela remuneração** (a faculdade de optar aplica-se apenas a Prefeito e a Vereador sem compatibilidade de horários — art. 38, II e III). "
            "**B está incorreta:** no art. 41, § 3º, a disponibilidade dá-se com remuneração **proporcional ao tempo de serviço** (e não integral). "
            "**D está incorreta:** o art. 41, § 1º, III, exige **lei complementar** (e não lei ordinária) para disciplinar a avaliação periódica de desempenho."
        ),
    },
    {
        "id": "q-leg-007",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Educação, Princípios e Autonomia (Arts. 205 a 208)",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "A respeito da seção 'Da Educação' na Constituição Federal de 1988 (arts. 205 a 208), analise as assertivas:\n\n"
            "I. O dever do Estado com a educação será efetivado mediante a garantia de educação básica obrigatória e gratuita dos 4 (quatro) aos 17 (dezessete) anos de idade.\n"
            "II. O acesso ao ensino obrigatório e gratuito constitui direito público subjetivo.\n"
            "III. A autonomia didático-científica, administrativa e de gestão financeira e patrimonial prevista no art. 207 aplica-se às universidades e também às instituições de pesquisa científica e tecnológica.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (todas corretas). "
            "**I está correta:** art. 208, I, da CF/88 (redação da EC nº 59/2009 — educação básica obrigatória e gratuita dos 4 aos 17 anos). "
            "**II está correta:** art. 208, § 1º, da CF/88. "
            "**III está correta:** art. 207, *caput* e § 2º, da CF/88 (o § 2º estende expressamente o disposto no artigo às instituições de pesquisa científica e tecnológica)."
        ),
    },
    {
        "id": "q-leg-008",
        "discipline": "legislacao",
        "module_id": "leg-01",
        "topic": "CF/88 — Financiamento da Educação, Ensino Religioso e PNE (Arts. 210, 212 e 214)",
        "difficulty": "Fácil",
        "style_tag": "Pegadinha de Prazo",
        "stem": (
            "Conforme os arts. 210, 212 e 214 da Constituição Federal de 1988, a União aplicará, anualmente, na "
            "manutenção e desenvolvimento do ensino, nunca menos de ______ da receita resultante de impostos, "
            "enquanto os Estados, o Distrito Federal e os Municípios aplicarão, no mínimo, ______, e o Plano "
            "Nacional de Educação (PNE) terá duração ______.\n\n"
            "Assinale a alternativa que preenche, correta e respectivamente, as lacunas acima."
        ),
        "options": {
            "A": "18% (dezoito por cento) – 25% (vinte e cinco por cento) – decenal",
            "B": "25% (vinte e cinco por cento) – 18% (dezoito por cento) – decenal",
            "C": "18% (dezoito por cento) – 25% (vinte e cinco por cento) – quinquenal",
            "D": "15% (quinze por cento) – 20% (vinte por cento) – quadrienal",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A**. Conforme o art. 212, *caput*, da CF/88, a União aplicará nunca menos de **18%** e os Estados, o DF e os Municípios **25%, no mínimo**, da receita resultante de impostos na manutenção e desenvolvimento do ensino. "
            "E nos termos do art. 214, *caput*, da CF/88, o Plano Nacional de Educação tem duração **decenal** (10 anos). "
            "As alternativas **B**, **C** e **D** invertem os percentuais constitucionais ou alteram a duração do PNE."
        ),
    },
    # =========================================================================
    # MÓDULO LEG-02 — LEI Nº 8.112/1990 (REGIME JURÍDICO ÚNICO — 8 QUESTÕES)
    # =========================================================================
    {
        "id": "q-leg-009",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Formas de Provimento e Vacância (Arts. 8º e 33)",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "De acordo com a Lei nº 8.112/1990 (arts. 8º e 33), assinale a alternativa que apresenta **duas** "
            "hipóteses que figuram, **simultaneamente**, como formas de provimento e como formas de vacância de "
            "cargo público federal."
        ),
        "options": {
            "A": "Transferência e ascensão.",
            "B": "Promoção e readaptação.",
            "C": "Reversão e recondução.",
            "D": "Redistribuição e aproveitamento.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. Tanto a **promoção** quanto a **readaptação** constam simultaneamente no rol de formas de provimento (art. 8º, II e V) e no rol de formas de vacância (art. 33, III e VI) da Lei nº 8.112/1990. "
            "**A está incorreta:** transferência e ascensão foram revogadas pela Lei nº 9.527/1997. "
            "**C está incorreta:** reversão e recondução são apenas formas de provimento (art. 8º, VI e IX). "
            "**D está incorreta:** redistribuição é forma de deslocamento de cargo (art. 37), não de provimento nem de vacância."
        ),
    },
    {
        "id": "q-leg-010",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Prazos de Posse e Exercício (Arts. 13 e 15)",
        "difficulty": "Fácil",
        "style_tag": "Pegadinha de Prazo",
        "stem": (
            "João foi aprovado em concurso público para o IFFar e teve seu ato de nomeação publicado no Diário "
            "Oficial da União. Nos termos dos arts. 13 e 15 da Lei nº 8.112/1990, se João deixar transcorrer "
            "in albis o prazo legal para a posse, e caso outro candidato empossado (Maria) não entre em exercício "
            "no prazo legal, quais são, respectivamente, os prazos e as consequências jurídicas aplicáveis?"
        ),
        "options": {
            "A": "30 dias para posse (demissão de João) e 30 dias para exercício (exoneração de Maria).",
            "B": "15 dias para posse (ato tornado sem efeito) e 30 dias para exercício (demissão de Maria).",
            "C": "30 dias para posse (ato de provimento tornado sem efeito) e 15 dias para exercício (exoneração de ofício de Maria).",
            "D": "30 dias para posse (exoneração de ofício de João) e 15 dias para exercício (ato de posse tornado sem efeito).",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C**. Conforme o art. 13, §§ 1º e 6º, da Lei nº 8.112/1990, a posse ocorrerá no prazo de **30 dias** contados da publicação do ato de provimento; não ocorrendo no prazo, o ato de provimento será **tornado sem efeito**. "
            "Já pelo art. 15, §§ 1º e 2º, o prazo para entrar em exercício é de **15 dias** contados da data da posse, e o servidor que não entrar em exercício será **exonerado do cargo** (exoneração de ofício). "
            "As demais alternativas invertem os prazos ou aplicam demissão/exoneração indevidamente."
        ),
    },
    {
        "id": "q-leg-011",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Provimentos Derivados e Estágio Probatório (Arts. 20 a 29)",
        "difficulty": "Média",
        "style_tag": "Lei Seca",
        "stem": (
            "Relacione corretamente o conceito de provimento derivado previsto na Lei nº 8.112/1990 e assinale a "
            "alternativa **correta**."
        ),
        "options": {
            "A": "Reversão é o retorno do servidor estável ao cargo anteriormente ocupado em decorrência de inabilitação em estágio probatório relativo a outro cargo.",
            "B": "Recondução é o retorno à atividade de servidor aposentado por invalidez quando junta médica oficial declarar insubsistentes os motivos da aposentadoria.",
            "C": "Readaptação é a reinvestidura do servidor estável no cargo anteriormente ocupado quando invalidada a sua demissão por decisão administrativa ou judicial.",
            "D": "Na avaliação de desempenho durante o estágio probatório são observados os fatores assiduidade, disciplina, capacidade de iniciativa, produtividade e responsabilidade, devendo a avaliação ser submetida à homologação 4 (quatro) meses antes de findo o período.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (literalidade do art. 20, I a V e § 1º, da Lei nº 8.112/1990 — mnemônico RAPID). "
            "**A está incorreta:** a definição descrita é de **recondução** (art. 29, I), não de reversão. "
            "**B está incorreta:** a definição descrita é de **reversão** (art. 25, I), não de recondução. "
            "**C está incorreta:** a definição descrita é de **reintegração** (art. 28), enquanto readaptação (art. 24) decorre de limitação física ou mental."
        ),
    },
    {
        "id": "q-leg-012",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Remoção e Redistribuição (Arts. 36 e 37)",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Acerca dos institutos da remoção e da redistribuição disciplinados nos arts. 36 e 37 da Lei nº 8.112/1990, "
            "analise as assertivas a seguir:\n\n"
            "I. Remoção é o deslocamento do servidor, a pedido ou de ofício, no âmbito do mesmo quadro, com ou sem mudança de sede.\n"
            "II. Redistribuição é o deslocamento de cargo de provimento efetivo, ocupado ou vago no âmbito do quadro geral de pessoal, para outro órgão ou entidade do mesmo Poder, sempre no interesse da Administração.\n"
            "III. A remoção a pedido por motivo de saúde do servidor, cônjuge, companheiro ou dependente que viva às suas expensas depende da conveniência e oportunidade da Administração Pública.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A**. "
            "**I está correta:** literalidade do art. 36, *caput*, da Lei nº 8.112/1990. "
            "**II está correta:** literalidade do art. 37, *caput* e inc. I, da Lei nº 8.112/1990. "
            "**III está incorreta:** segundo o art. 36, parágrafo único, III, *b*, a remoção por motivo de saúde (condicionada à comprovação por junta médica oficial) ocorre **independentemente do interesse da Administração** (é direito subjetivo do servidor, ato vinculado!)."
        ),
    },
    {
        "id": "q-leg-013",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Vantagens, Licenças e Concessões (Arts. 49, 81, 87, 91 e 97)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": (
            "Considerando os direitos, vantagens, licenças e concessões da Lei nº 8.112/1990, assinale a "
            "alternativa **INCORRETA**."
        ),
        "options": {
            "A": "As indenizações (ajuda de custo, diárias, transporte e auxílio-moradia) não se incorporam ao vencimento ou provento para qualquer efeito.",
            "B": "Após cada quinquênio de efetivo exercício, o servidor poderá, no interesse da Administração, afastar-se do exercício do cargo efetivo, com a respectiva remuneração, por até três meses, para participar de curso de capacitação profissional.",
            "C": "O servidor ocupante de cargo efetivo, inclusive durante o estágio probatório, poderá obter licença para tratar de interesses particulares pelo prazo de até três anos consecutivos, sem remuneração.",
            "D": "Sem qualquer prejuízo, poderá o servidor ausentar-se do serviço por 1 (um) dia para doação de sangue e por 8 (oito) dias consecutivos em razão de casamento ou falecimento do cônjuge, companheiro, pais, filhos ou irmãos.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (incorreta). O art. 91, *caput* (combinado com o art. 20, § 4º), da Lei nº 8.112/1990 estabelece expressamente que a licença para tratar de interesses particulares **NÃO** pode ser concedida a servidor que esteja em **estágio probatório** ('desde que não esteja em estágio probatório'). "
            "**A está correta** (art. 49, § 1º, e art. 51). "
            "**B está correta** (art. 87, *caput*). "
            "**D está correta** (art. 97, I e III)."
        ),
    },
    {
        "id": "q-leg-014",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Proibições e Independência das Instâncias (Arts. 117 e 126)",
        "difficulty": "Difícil",
        "style_tag": "Caso Prático",
        "stem": (
            "Sobre o regime de proibições (art. 117) e de responsabilidades (arts. 121 a 126) da Lei nº 8.112/1990, "
            "assinale a alternativa **correta**."
        ),
        "options": {
            "A": "Ao servidor público federal é proibido participar de sociedade privada mesmo na simples qualidade de acionista ou cotista sem poderes de gerência.",
            "B": "A absolvição do servidor em processo criminal por insuficiência de provas afasta automaticamente a sua responsabilidade administrativa sobre o mesmo fato.",
            "C": "É proibido ao servidor manter sob sua chefia imediata, em cargo ou função de confiança, cônjuge, companheiro ou parente até o segundo grau civil.",
            "D": "A obrigação de reparar o dano civil causado ao erário extingue-se com o falecimento do servidor, não podendo ser executada contra seus sucessores.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (literalidade do art. 117, VIII, da Lei nº 8.112/1990 — parente até o **segundo grau civil** sob chefia imediata em cargo ou função de confiança). "
            "**A está incorreta:** o art. 117, X, proíbe participar de **gerência ou administração** de sociedade privada, mas **excetua** expressamente a participação na qualidade de acionista, cotista ou comanditário. "
            "**B está incorreta:** pelo art. 126, a responsabilidade administrativa só é afastada por absolvição criminal que **negue a existência do fato ou sua autoria** (insuficiência de provas não afasta!). "
            "**D está incorreta:** pelo art. 122, § 3º, a obrigação de reparar o dano **estende-se aos sucessores** até o limite do valor da herança recebida."
        ),
    },
    {
        "id": "q-leg-015",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Penalidades Disciplinares (Arts. 127 a 139)",
        "difficulty": "Média",
        "style_tag": "Pegadinha de Prazo",
        "stem": (
            "No tocante às penalidades disciplinares previstas na Lei nº 8.112/1990 (arts. 127 a 139), assinale a "
            "alternativa **correta**."
        ),
        "options": {
            "A": "A suspensão não poderá exceder de 90 (noventa) dias e, quando houver conveniência para o serviço, poderá ser convertida em multa, na base de 50% (cinquenta por cento) por dia de vencimento ou remuneração, ficando o servidor obrigado a permanecer em serviço.",
            "B": "Configura abandono de cargo a falta ao serviço, sem causa justificada, por sessenta dias, interpoladamente, durante o período de doze meses.",
            "C": "As penalidades de advertência e de suspensão terão seus registros cancelados após o decurso de 2 (dois) e 4 (quatro) anos de efetivo exercício, respectivamente.",
            "D": "O servidor que injustificadamente recusar-se a ser submetido a inspeção médica determinada pela autoridade competente será punido com demissão imediata.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A** (literalidade do art. 130, *caput* e § 2º, da Lei nº 8.112/1990). "
            "**B está incorreta:** 60 dias interpoladamente em 12 meses caracteriza **inassiduidade habitual** (art. 139); **abandono de cargo** é a ausência intencional por **mais de 30 dias consecutivos** (art. 138). "
            "**C está incorreta:** pelo art. 131, os prazos de cancelamento de registro são de **3 anos** (advertência) e **5 anos** (suspensão). "
            "**D está incorreta:** pelo art. 130, § 1º, a recusa injustificada à inspeção médica gera **suspensão de até 15 dias**, cessando os efeitos da penalidade uma vez cumprida a determinação."
        ),
    },
    {
        "id": "q-leg-016",
        "discipline": "legislacao",
        "module_id": "leg-02",
        "topic": "Lei nº 8.112/1990 — Prescrição, Sindicância e PAD (Arts. 142 a 152)",
        "difficulty": "Difícil",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Sobre a prescrição da ação disciplinar, a sindicância e o processo administrativo disciplinar (PAD) "
            "na Lei nº 8.112/1990, analise as assertivas:\n\n"
            "I. A ação disciplinar prescreve em 5 (cinco) anos quanto às infrações puníveis com demissão, cassação de aposentadoria ou disponibilidade e destituição de cargo em comissão; em 2 (dois) anos quanto à suspensão; e em 180 (cento e oitenta) dias quanto à advertência.\n"
            "II. O prazo de prescrição começa a correr da data em que o fato se tornou conhecido.\n"
            "III. Da sindicância poderá resultar a aplicação de penalidade de advertência ou de suspensão de até 60 (sessenta) dias.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. "
            "**I está correta:** literalidade do art. 142, I, II e III, da Lei nº 8.112/1990. "
            "**II está correta:** literalidade do art. 142, § 1º (pegadinha clássica: não conta da data da prática, mas da data em que o fato **se tornou conhecido**). "
            "**III está incorreta:** nos termos do art. 145, II, e do art. 146, da sindicância só pode resultar suspensão de até **30 dias** (não 60 dias!). Para suspensão superior a 30 dias é obrigatória a instauração de PAD."
        ),
    },
    # =========================================================================
    # MÓDULO LEG-03 — LEI Nº 11.892/2008 & LEI Nº 11.091/2005 ATUALIZADA (8 QUESTÕES)
    # =========================================================================
    {
        "id": "q-leg-017",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.892/2008 — Rede Federal e Natureza Jurídica dos IFs (Arts. 1º e 2º)",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "Nos termos dos arts. 1º e 2º da Lei nº 11.892/2008, sobre a Rede Federal de Educação Profissional, "
            "Científica e Tecnológica e os Institutos Federais, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "Os Institutos Federais têm natureza jurídica de fundação pública de direito privado, vinculados ao Ministério da Ciência e Tecnologia.",
            "B": "Para efeito da incidência das disposições que regem a regulação, avaliação e supervisão das instituições e dos cursos de educação superior, os Institutos Federais são equiparados às universidades federais.",
            "C": "O Colégio Pedro II não integra a Rede Federal de Educação Profissional, Científica e Tecnológica.",
            "D": "Os Institutos Federais dependem de autorização prévia do Congresso Nacional para criar e extinguir cursos nos limites de sua área de atuação territorial.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B** (literalidade do art. 2º, § 1º, da Lei nº 11.892/2008). "
            "**A está incorreta:** são **autarquias** vinculadas ao **Ministério da Educação** (art. 1º, *caput* e parágrafo único). "
            "**C está incorreta:** o Colégio Pedro II integra expressamente a Rede Federal (art. 1º, V, incluído pela Lei nº 12.677/2012). "
            "**D está incorreta:** conforme o art. 2º, § 3º, os IFs têm **autonomia** para criar e extinguir cursos e registrar diplomas mediante autorização do seu **Conselho Superior**."
        ),
    },
    {
        "id": "q-leg-018",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.892/2008 — Objetivos e Percentuais Mínimos de Vagas (Arts. 7º e 8º)",
        "difficulty": "Fácil",
        "style_tag": "Pegadinha de Prazo",
        "stem": (
            "De acordo com o art. 8º da Lei nº 11.892/2008, no desenvolvimento da sua ação acadêmica, o Instituto "
            "Federal, em cada exercício, deverá garantir os seguintes percentuais mínimos de suas vagas:"
        ),
        "options": {
            "A": "Mínimo de 50% (cinquenta por cento) para educação profissional técnica de nível médio, prioritariamente na forma integrada, e mínimo de 20% (vinte por cento) para cursos de licenciatura e programas especiais de formação pedagógica.",
            "B": "Mínimo de 60% (sessenta por cento) para educação profissional técnica de nível médio e mínimo de 25% (vinte e cinco por cento) para cursos de bacharelado e engenharia.",
            "C": "Máximo de 50% (cinquenta por cento) para cursos técnicos de nível médio e mínimo de 30% (trinta por cento) para cursos de licenciatura.",
            "D": "Mínimo de 40% (quarenta por cento) para cursos técnicos subsequentes e mínimo de 20% (vinte por cento) para pós-graduação stricto sensu.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A** (literalidade do art. 8º combinado com o art. 7º, I e VI, *b*, da Lei nº 11.892/2008). "
            "O art. 8º impõe **mínimo de 50%** das vagas para educação profissional técnica de nível médio (prioritariamente na forma de cursos integrados) e **mínimo de 20%** para cursos de licenciatura e programas especiais de formação pedagógica (sobretudo nas áreas de ciências e matemática e para a educação profissional). "
            "As alternativas **B**, **C** e **D** adulteram os percentuais ou substituem 'mínimo' por 'máximo'."
        ),
    },
    {
        "id": "q-leg-019",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.892/2008 — Estrutura Multicampi e Órgãos Superiores (Arts. 9º e 10)",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Analise as assertivas a seguir com base nos arts. 9º e 10 da Lei nº 11.892/2008:\n\n"
            "I. Cada Instituto Federal é organizado em estrutura multicampi, com proposta orçamentária anual identificada para cada campus e a reitoria, exceto no que diz respeito a pessoal, encargos sociais e benefícios aos servidores.\n"
            "II. O Colégio de Dirigentes, de caráter consultivo, é presidido pelo Reitor e integrado pelos Pró-Reitores e pelos Diretores-Gerais dos campi.\n"
            "III. O Conselho Superior possui caráter consultivo e deliberativo, assegurada a representação paritária dos segmentos que compõem a comunidade acadêmica.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas II e III.",
            "C": "Apenas I e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (todas corretas). "
            "**I está correta:** literalidade do art. 9º da Lei nº 11.892/2008 (orçamento identificado por campus e reitoria, com a exceção expressa de pessoal, encargos sociais e benefícios). "
            "**II está correta:** art. 10, § 1º e § 2º (Colégio de Dirigentes = caráter **consultivo**). "
            "**III está correta:** art. 10, § 3º (Conselho Superior = caráter **consultivo e deliberativo**, com representação paritária dos segmentos da comunidade acadêmica)."
        ),
    },
    {
        "id": "q-leg-020",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.892/2008 — Reitor, Pró-Reitores e Diretores-Gerais (Arts. 11 a 13)",
        "difficulty": "Difícil",
        "style_tag": "Caso Prático",
        "stem": (
            "Mariana é Analista de Tecnologia da Informação (servidora TAE efetiva de nível superior) do IFFar há "
            "6 anos, possui título de Doutora e concluiu curso de formação para exercício de função de gestão na "
            "Administração Pública. Com base nos arts. 11, 12 e 13 da Lei nº 11.892/2008, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "Mariana pode candidatar-se ao cargo de Reitora do IFFar, pois possui mais de 5 anos de efetivo exercício e título de doutora.",
            "B": "Mariana pode ser nomeada Pró-Reitora pelo Reitor e pode candidatar-se ao cargo de Diretora-Geral de campus, mas não pode candidatar-se ao cargo de Reitora.",
            "C": "Mariana não pode ocupar cargo de Pró-Reitora nem de Diretora-Geral de campus, pois tais cargos são privativos de docentes da carreira EBTT.",
            "D": "Caso seja eleita Diretora-Geral de campus, Mariana será nomeada pelo Presidente da República para mandato de 4 anos, vedada a recondução.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. "
            "Pelo art. 11, § 1º (Pró-Reitores) e art. 13, § 1º (Diretor-Geral de campus), podem ocupar esses cargos tanto docentes quanto **servidores ocupantes de cargo efetivo de nível superior da carreira dos TAEs**, desde que tenham no mínimo **5 anos** de efetivo exercício em IFEPT (e, para Diretor-Geral, atendam a uma das condições dos incisos I a III do art. 13, § 1º, como o curso de formação em gestão). "
            "Já o art. 12, § 1º, restringe a candidatura a **Reitor** aos **docentes** do quadro ativo permanente — logo, **A** está errada. "
            "**C está incorreta** porque TAEs de nível superior podem sim ser Pró-Reitores e Diretores-Gerais. "
            "**D está incorreta** porque o Diretor-Geral é nomeado pelo **Reitor** (não pelo Presidente) e é permitida **uma recondução** (art. 13, *caput*)."
        ),
    },
    {
        "id": "q-leg-021",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.091/2005 (Atualizada pela Lei nº 14.695/2023) — Bolsas e Atribuições (Arts. 3º e 8º)",
        "difficulty": "Média",
        "style_tag": "Atualização Legislativa",
        "stem": (
            "Considerando a Lei nº 11.091/2005 (PCCTAE), com a atualização promovida pela Lei nº 14.695/2023, "
            "sobre a gestão de cargos, concessão de bolsas e atribuições gerais dos servidores técnico-administrativos "
            "em educação, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "As Instituições Federais de Ensino ficam autorizadas a conceder bolsas de pesquisa, de desenvolvimento, de inovação e de intercâmbio aos servidores ocupantes de cargo efetivo técnico-administrativo que estejam efetivamente envolvidos nessas atividades.",
            "B": "As atribuições gerais do art. 8º restringem a atuação dos TAEs exclusivamente às rotinas administrativas de secretaria, vedando-lhes apoio técnico a projetos de pesquisa e extensão.",
            "C": "É vedada aos servidores técnico-administrativos a percepção de bolsas de pesquisa ou inovação, prerrogativa exclusiva da carreira do magistério federal.",
            "D": "O ingresso nos cargos do PCCTAE pode ocorrer por concurso público ou por processo seletivo simplificado de análise curricular para provimento efetivo.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A** (literalidade do art. 3º, parágrafo único, da Lei nº 11.091/2005, incluído pela **Lei nº 14.695/2023**). "
            "**B está incorreta:** o art. 8º, I e II, prevê expressamente que compete aos TAEs planejar, organizar, executar ou avaliar atividades de apoio técnico-administrativo ao **ensino, à pesquisa e à extensão**. "
            "**C está incorreta:** contradiz diretamente a alteração da Lei nº 14.695/2023. "
            "**D está incorreta:** o art. 3º, V, e o art. 9º exigem investidura condicionada à aprovação em **concurso público** de provas ou de provas e títulos."
        ),
    },
    {
        "id": "q-leg-022",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.091/2005 (Atualizada pela Lei nº 15.141/2025) — Padrões e Progressão",
        "difficulty": "Difícil",
        "style_tag": "Atualização Legislativa",
        "stem": (
            "A Lei nº 15.141/2025 reestruturou o Plano de Carreira dos Cargos Técnico-Administrativos em Educação "
            "(Lei nº 11.091/2005). Sobre a nova estrutura de padrões de vencimento e as regras vigentes de "
            "desenvolvimento na carreira, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "A matriz de vencimentos permanece dividida em 4 níveis de capacitação com 16 padrões cada, e a progressão por mérito exige interstício de 18 meses.",
            "B": "A progressão por mérito foi extinta pela Lei nº 15.141/2025, passando o servidor a avançar na tabela exclusivamente mediante conclusão de cursos de pós-graduação.",
            "C": "A carreira passou a ser estruturada em 19 padrões de vencimento, a progressão por mérito ocorre a cada 12 meses de efetivo exercício mediante avaliação de desempenho, e a aceleração da progressão por capacitação exige interstício de 5 anos (60 meses).",
            "D": "O PCCTAE passou a ser organizado em apenas 3 níveis de classificação (C, D e E), com interstício de 24 meses para a progressão por mérito.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C**. Com a reestruturação promovida pela **Lei nº 15.141/2025** na Lei nº 11.091/2005: "
            "(1) a tabela passou a ter **19 padrões de vencimento**; "
            "(2) a **Progressão por Mérito** (art. 10-B, § 1º) passou a ocorrer a cada **12 meses** de efetivo exercício mediante resultado fixado em avaliação de desempenho (substituindo os antigos 18 meses); e "
            "(3) a antiga progressão por capacitação foi substituída pela **Aceleração da Progressão por Capacitação**, exigindo interstício de **5 anos (60 meses)** e carga horária mínima de capacitação. "
            "**A** reproduz as regras antigas superadas; **B** e **D** inventam extinções e reduções de níveis (os níveis continuam A, B, C, D e E)."
        ),
    },
    {
        "id": "q-leg-023",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.091/2005 (Atualizada pela Lei nº 15.141/2025) — Incentivo à Qualificação (Art. 12-A)",
        "difficulty": "Média",
        "style_tag": "Atualização Legislativa",
        "stem": (
            "Um Analista de Tecnologia da Informação (Nível E — requisito de ingresso: graduação) conclui um curso "
            "de **Mestrado** em Educação e outro colega Analista de TI conclui **Especialização (360h)** em Gestão "
            "Pública. De acordo com o **art. 12-A** da Lei nº 11.091/2005 (incluído pela Lei nº 15.141/2025), quais "
            "percentuais de Incentivo à Qualificação (IQ) incidem sobre o padrão de vencimento de cada servidor, "
            "respectivamente?"
        ),
        "options": {
            "A": "52% para o Mestrado e 30% para a Especialização, independentemente da relação direta ou indireta do curso com o ambiente organizacional.",
            "B": "35% para o Mestrado e 20% para a Especialização, pois ambos os cursos possuem relação meramente indireta com a área de Tecnologia da Informação.",
            "C": "75% para o Mestrado e 25% para a Especialização, condicionados à aprovação prévia da relação direta pelo ambiente organizacional.",
            "D": "52% para o Mestrado e 25% para a Especialização, sendo obrigatória a comprovação de correlação direta com o cargo ocupado.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A**. A **Lei nº 15.141/2025** inseriu o **art. 12-A** na Lei nº 11.091/2005, **eliminando a antiga distinção entre relação direta e relação indireta** com o ambiente organizacional. "
            "Os percentuais únicos vigentes do Anexo IV sobre o padrão de vencimento são: Ensino Fundamental (10%), Ensino Médio (15%), Médio Profissionalizante/Técnico (20%), **Graduação (25%)**, **Especialização ≥ 360h (30%)**, **Mestrado (52%)** e **Doutorado (75%)**. "
            "**B**, **C** e **D** usam percentuais incorretos ou a regra revogada de relação direta/indireta."
        ),
    },
    {
        "id": "q-leg-024",
        "discipline": "legislacao",
        "module_id": "leg-03",
        "topic": "Lei nº 11.091/2005 — Regras do Incentivo à Qualificação e CIS",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Sobre as regras gerais do Incentivo à Qualificação e da gestão do PCCTAE na Lei nº 11.091/2005, "
            "analise as assertivas a seguir:\n\n"
            "I. Os percentuais do Incentivo à Qualificação não são acumuláveis entre si, prevalecendo sempre o percentual correspondente à maior titulação apresentada.\n"
            "II. O Incentivo à Qualificação incorpora-se aos proventos de aposentadoria e pensões, desde que o certificado ou diploma tenha sido obtido até a data da inativação ou da instituição da pensão.\n"
            "III. Cada Instituição Federal de Ensino contará com uma Comissão Interna de Supervisão do Plano de Carreira (CIS), composta por servidores integrantes do PCCTAE, para acompanhar, orientar, fiscalizar e avaliar a implementação do plano.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (todas corretas). "
            "**I está correta:** os percentuais do IQ não são acumuláveis entre si (ex.: quem já recebe 30% por especialização e apresenta mestrado passa a receber 52%, e não 30%+52%). "
            "**II está correta:** o IQ incorpora-se aos proventos de aposentadoria e pensões se o título foi obtido até a data da aposentadoria ou instituição da pensão (art. 12-A / regras do IQ na Lei 11.091/05). "
            "**III está correta:** previsão expressa do art. 22, § 3º, da Lei nº 11.091/2005."
        ),
    },
    # =========================================================================
    # MÓDULO LEG-04 — ÉTICA, IMPROBIDADE (PÓS-2021) E ASSÉDIO (7 QUESTÕES)
    # =========================================================================
    {
        "id": "q-leg-025",
        "discipline": "legislacao",
        "module_id": "leg-04",
        "topic": "Decreto nº 1.171/1994 — Regras Deontológicas e Abrangência",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Com base no Código de Ética Profissional do Servidor Público Civil do Poder Executivo Federal "
            "(Decreto nº 1.171/1994), analise as assertivas:\n\n"
            "I. A função pública deve ser tida como exercício profissional e, portanto, integra-se na vida particular de cada servidor público, de modo que fatos da vida privada podem acrescer ou diminuir seu bom conceito funcional.\n"
            "II. Deixar qualquer pessoa à espera de solução que compete ao setor, permitindo a formação de longas filas ou atrasos, caracteriza não apenas atitude contra a ética, mas principalmente grave dano moral aos usuários.\n"
            "III. As normas do Decreto nº 1.171/1994 não alcançam estagiários nem colaboradores que prestam serviço sem retribuição financeira a órgãos federais.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. "
            "**I está correta:** literalidade da Seção I, inc. VI, do Anexo do Decreto nº 1.171/1994. "
            "**II está correta:** literalidade da Seção I, inc. X, do Anexo do Decreto nº 1.171/1994. "
            "**III está incorreta:** o Capítulo II, inc. XXIV, define como servidor público para fins éticos todo aquele que preste serviços de natureza permanente, temporária ou excepcional, **ainda que sem retribuição financeira**, desde que ligado direta ou indiretamente a órgão do poder estatal."
        ),
    },
    {
        "id": "q-leg-026",
        "discipline": "legislacao",
        "module_id": "leg-04",
        "topic": "Decreto nº 1.171/1994 — Comissão de Ética, Penalidade e Vedações",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "Segundo o Decreto nº 1.171/1994, qual é a **única** penalidade aplicável ao servidor público pela "
            "Comissão de Ética e qual requisito formal deve constar de sua aplicação?"
        ),
        "options": {
            "A": "Advertência verbal, lavrada em ata assinada apenas pelo Presidente da Comissão.",
            "B": "Suspensão de até 15 dias, mediante portaria publicada no Diário Oficial da União.",
            "C": "Censura, fundamentada no respectivo parecer assinado por todos os integrantes da Comissão, com ciência do faltoso.",
            "D": "Censura ou advertência escrita, decidida por maioria simples dos integrantes da Comissão, dispensada a ciência do faltoso.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (literalidade do Capítulo II, inc. XXII, do Anexo do Decreto nº 1.171/1994: "
            "'A pena aplicável ao servidor público pela Comissão de Ética é a de **censura** e sua fundamentação constará do respectivo **parecer**, assinado por **todos os seus integrantes**, com **ciência do faltoso**'). "
            "As alternativas **A**, **B** e **D** atribuem à Comissão de Ética penalidades da Lei nº 8.112/90 ou alteram a exigência de assinatura de todos os integrantes e ciência do faltoso."
        ),
    },
    {
        "id": "q-leg-027",
        "discipline": "legislacao",
        "module_id": "leg-04",
        "topic": "Lei nº 8.429/1992 (Pós-Lei nº 14.230/2021) — Dolo Específico e Categorias",
        "difficulty": "Média",
        "style_tag": "Atualização Legislativa",
        "stem": (
            "A Lei nº 14.230/2021 promoveu profundas alterações na Lei de Improbidade Administrativa (Lei nº 8.429/1992). "
            "À luz do texto vigente, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "Os atos de improbidade que causam prejuízo ao erário (art. 10) continuam admitindo punição nas modalidades dolosa e culposa.",
            "B": "A configuração de qualquer ato de improbidade administrativa exige comprovação de dolo específico, entendido como a vontade livre e consciente de alcançar o resultado ilícito, sendo taxativo o rol do art. 11 (violação aos princípios).",
            "C": "A simples voluntariedade do agente ou a divergência interpretativa da lei baseada em jurisprudência não pacificada bastam para caracterizar ato de improbidade administrativa.",
            "D": "O particular que concorre dolosamente com agente público para a prática de ato de improbidade não se sujeita às disposições da Lei nº 8.429/1992.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B** (arts. 1º, §§ 1º e 2º, e 11 da Lei nº 8.429/1992 com redação da Lei nº 14.230/2021). "
            "Após 2021, **todas** as modalidades exigem **dolo específico** (extinta a culpa!) e o rol do **art. 11** tornou-se **taxativo** (caiu o advérbio 'notadamente', mantido nos arts. 9º e 10). "
            "**A está incorreta:** foi extinta a modalidade culposa no art. 10. "
            "**C está incorreta:** o art. 1º, § 2º, afirma que **não basta a voluntariedade do agente**, e o art. 1º, § 8º, afasta a improbidade em caso de divergência interpretativa baseada em jurisprudência. "
            "**D está incorreta:** o art. 3º submete às disposições da lei o terceiro que **induza ou concorra dolosamente** para a prática do ato."
        ),
    },
    {
        "id": "q-leg-028",
        "discipline": "legislacao",
        "module_id": "leg-04",
        "topic": "Lei nº 8.429/1992 (Pós-Lei nº 14.230/2021) — Sanções do Art. 12",
        "difficulty": "Difícil",
        "style_tag": "Pegadinha de Prazo",
        "stem": (
            "De acordo com o art. 12 da Lei nº 8.429/1992 (com a redação conferida pela Lei nº 14.230/2021), "
            "assinale a alternativa **correta** quanto às sanções cominadas às categorias de improbidade administrativa."
        ),
        "options": {
            "A": "Para os atos que atentam contra os princípios da Administração Pública (art. 11), aplicam-se multa civil de até 24 vezes o valor da remuneração do agente e proibição de contratar com o poder público por prazo não superior a 4 anos, não havendo previsão de perda da função pública nem de suspensão dos direitos políticos.",
            "B": "Para os atos que importam enriquecimento ilícito (art. 9º), a suspensão dos direitos políticos varia de 8 a 10 anos e a multa civil pode chegar a até três vezes o valor do acréscimo patrimonial.",
            "C": "Para os atos que causam prejuízo ao erário (art. 10), a suspensão dos direitos políticos e a proibição de contratar com o poder público têm prazo máximo de 14 anos.",
            "D": "A perda da função pública e a suspensão dos direitos políticos efetivam-se imediatamente com a prolação da sentença condenatória de primeiro grau, independentemente de trânsito em julgado.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A** (literalidade do art. 12, III, da Lei nº 8.429/1992 pós-Lei nº 14.230/2021 — a reforma retirou perda da função pública e suspensão de direitos políticos para o art. 11!). "
            "**B está incorreta:** traz os valores **antigos** (revogados!). Hoje, no art. 12, I (art. 9º), a suspensão dos direitos políticos é **até 14 anos** e a multa é equivalente ao valor do acréscimo patrimonial (podendo ser aumentada até o dobro se ineficaz — § 2º). "
            "**C está incorreta:** para o art. 10 (art. 12, II), o prazo máximo é de **até 12 anos** (14 anos é do art. 9º!). "
            "**D está incorreta:** pelo art. 20, *caput*, perda da função pública e suspensão dos direitos políticos só se efetivam com o **trânsito em julgado** da sentença condenatória."
        ),
    },
    {
        "id": "q-leg-029",
        "discipline": "legislacao",
        "module_id": "leg-04",
        "topic": "Lei nº 8.429/1992 — Prescrição (Art. 23) e Legitimidade Ativa (Art. 17 + STF)",
        "difficulty": "Difícil",
        "style_tag": "Atualização Legislativa",
        "stem": (
            "No que se refere à prescrição e à legitimidade ativa na ação de improbidade administrativa "
            "(Lei nº 8.429/1992, atualizada pela Lei nº 14.230/2021 e interpretada pelo STF), assinale a alternativa **correta**."
        ),
        "options": {
            "A": "A ação para aplicação das sanções prescreve em 5 (cinco) anos contados do término do exercício de mandato, de cargo em comissão ou de função de confiança.",
            "B": "A ação para aplicação das sanções prescreve em 8 (oito) anos contados a partir da ocorrência do fato ou, no caso de infrações permanentes, do dia em que cessou a permanência.",
            "C": "As ações de ressarcimento ao erário fundadas na prática de ato doloso de improbidade administrativa prescrevem no mesmo prazo de 8 anos previsto no art. 23.",
            "D": "Segundo o Supremo Tribunal Federal (ADIs 7.042 e 7.043), apenas o Ministério Público possui legitimidade ativa para propor ação de improbidade administrativa, sendo vedada a atuação da pessoa jurídica interessada.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B** (literalidade do art. 23, *caput*, da Lei nº 8.429/1992 com redação da Lei nº 14.230/2021). "
            "**A está incorreta:** reproduz a regra antiga (revogada em 2021). "
            "**C está incorreta:** conforme o Tema 897 de Repercussão Geral do STF, são **imprescritíveis** as ações de ressarcimento ao erário fundadas na prática de ato **doloso** tipificado na LIA. "
            "**D está incorreta:** nas **ADIs 7.042 e 7.043**, o STF afastou a exclusividade do MP e reconheceu a **legitimidade ativa concorrente e disjuntiva** do Ministério Público e da pessoa jurídica interessada."
        ),
    },
    {
        "id": "q-leg-030",
        "discipline": "legislacao",
        "module_id": "leg-04",
        "topic": "Lei nº 14.540/2023 — Abrangência do Programa de Prevenção ao Assédio Sexual",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "A respeito do Programa de Prevenção e Enfrentamento ao Assédio Sexual e demais Crimes contra a "
            "Dignidade Sexual e à Violência Sexual (Lei nº 14.540/2023), analise as assertivas:\n\n"
            "I. O Programa aplica-se aos órgãos e entidades da Administração Pública direta e indireta, federal, estadual, distrital e municipal.\n"
            "II. O Programa estende-se às instituições privadas em que sejam prestados serviços públicos por meio de concessão, permissão, autorização ou outra forma de delegação, após regulamentação pelo respectivo ente federativo.\n"
            "III. Nas duas primeiras etapas da educação básica, a aplicação da Lei nº 14.540/2023 restringe-se à formação continuada dos profissionais da educação.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (todas corretas). "
            "**I está correta:** arts. 1º e 2º, *caput*, da Lei nº 14.540/2023 (abrange todas as esferas federativas — União, Estados, DF e Municípios). "
            "**II está correta:** art. 2º, § 1º, combinado com o art. 6º da Lei nº 14.540/2023. "
            "**III está correta:** literalidade do art. 2º, § 2º, da Lei nº 14.540/2023."
        ),
    },
    {
        "id": "q-leg-031",
        "discipline": "legislacao",
        "module_id": "leg-04",
        "topic": "Lei nº 14.540/2023 — Diretrizes, Sigilo, Retaliações e Guarda de Registros",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": (
            "Sobre os objetivos, diretrizes, proteção contra retaliações e guarda de documentos previstos na "
            "Lei nº 14.540/2023, assinale a alternativa **INCORRETA**."
        ),
        "options": {
            "A": "Constitui diretriz do Programa estabelecer procedimentos claros para encaminhamento de reclamações e denúncias, assegurados o sigilo e o devido processo legal.",
            "B": "Serão apuradas eventuais retaliações praticadas contra vítimas, testemunhas e auxiliares em investigações ou processos que apurem assédio sexual ou violência sexual.",
            "C": "Os órgãos e entidades abrangidos devem manter arquivados, em meio físico ou eletrônico, pelo prazo de 5 (cinco) anos, os registros de frequência nos programas de capacitação.",
            "D": "A capacitação dos agentes públicos prevista no Programa é facultativa e só pode ser ofertada na modalidade presencial, vedada a educação a distância.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (incorreta). Nos termos dos arts. 4º e 5º da Lei nº 14.540/2023, a capacitação dos agentes públicos integra os objetivos e diretrizes obrigatórias do Programa e pode ser realizada **na modalidade presencial ou a distância**. "
            "**A está correta** (art. 5º, VI). "
            "**B está correta** (art. 5º, § 2º, I a III). "
            "**C está correta** (art. 7º — prazo de guarda de **5 anos**)."
        ),
    },
    # =========================================================================
    # MÓDULO LEG-05 — LEI Nº 9.784/1999 & LDB LEI Nº 9.394/1996 (7 QUESTÕES)
    # =========================================================================
    {
        "id": "q-leg-032",
        "discipline": "legislacao",
        "module_id": "leg-05",
        "topic": "Lei nº 9.784/1999 — Âmbito, Princípios e Direitos do Administrado (Arts. 1º a 4º)",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "De acordo com os arts. 1º a 4º da Lei nº 9.784/1999 (Processo Administrativo Federal), assinale a "
            "alternativa **correta**."
        ),
        "options": {
            "A": "Os preceitos da Lei nº 9.784/1999 não se aplicam aos órgãos dos Poderes Legislativo e Judiciário da União, mesmo quando no desempenho de função administrativa.",
            "B": "Nos processos administrativos federais, a interpretação da norma administrativa deve ocorrer da forma que melhor garanta o atendimento do fim público a que se dirige, vedada aplicação retroativa de nova interpretação.",
            "C": "É obrigatória a representação do administrado por advogado em todo e qualquer processo administrativo federal, sob pena de nulidade absoluta.",
            "D": "Os atos do processo administrativo dependem sempre de forma solene e reconhecimento de firma em cartório, ainda que não haja dúvida quanto à autenticidade.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B** (literalidade do art. 2º, parágrafo único, XIII, da Lei nº 9.784/1999 — segurança jurídica: **vedada aplicação retroativa de nova interpretação**). "
            "**A está incorreta:** o art. 1º, § 1º, estende expressamente a lei aos órgãos dos Poderes Legislativo e Judiciário da União quando no desempenho de função administrativa. "
            "**C está incorreta:** o art. 3º, IV, prevê assistência **facultativa** por advogado (salvo quando obrigatória por força de lei). "
            "**D está incorreta:** pelo art. 22, *caput* e § 2º, vigora o formalismo moderado e o reconhecimento de firma só é exigido quando houver imposição legal ou dúvida de autenticidade."
        ),
    },
    {
        "id": "q-leg-033",
        "discipline": "legislacao",
        "module_id": "leg-05",
        "topic": "Lei nº 9.784/1999 — Competência, Delegação e Avocação (Arts. 11 a 15)",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "Conforme o art. 13 da Lei nº 9.784/1999, **NÃO** podem ser objeto de delegação:"
        ),
        "options": {
            "A": "A edição de atos de caráter normativo, a decisão de recursos administrativos e as matérias de competência exclusiva do órgão ou autoridade.",
            "B": "Os atos de expediente interno, as matérias de competência concorrente e a emissão de certidões administrativas.",
            "C": "A edição de atos normativos, a prática de atos de instrução processual e a assinatura de convênios com outros órgãos não subordinados.",
            "D": "A decisão de recursos administrativos, os atos praticados por órgãos sem subordinação hierárquica e o arquivamento de pedidos por desistência.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A** (literalidade do art. 13, I, II e III, da Lei nº 9.784/1999 — mnemônico **CE-NO-RA**: **C**ompetência **E**xclusiva, atos **NO**rmativos e decisão de **R**ecursos **A**dministrativos). "
            "As alternativas **B**, **C** e **D** inserem atos plenamente delegáveis ou violam o art. 12 (que permite delegação mesmo a órgãos **não** subordinados hierarquicamente)."
        ),
    },
    {
        "id": "q-leg-034",
        "discipline": "legislacao",
        "module_id": "leg-05",
        "topic": "Lei nº 9.784/1999 — Impedimento e Suspeição (Arts. 18 a 21)",
        "difficulty": "Média",
        "style_tag": "Caso Prático",
        "stem": (
            "Em processo administrativo no âmbito do IFFar, o servidor Carlos atua como relator de requerimento "
            "apresentado por seu amigo íntimo, enquanto a servidora Patrícia atua em outro processo no qual sua "
            "irmã (parente de 2º grau) atuou como testemunha. À luz dos arts. 18 a 21 da Lei nº 9.784/1999, "
            "assinale a alternativa **correta**."
        ),
        "options": {
            "A": "Ambos os servidores incorrem em hipótese de impedimento absoluto, cuja omissão não gera consequência disciplinar.",
            "B": "Carlos pode ser arguido de suspeição (por amizade íntima), enquanto Patrícia está impedida (participação de parente até o 3º grau como testemunha), constituindo falta grave a omissão de Patrícia em comunicar o impedimento.",
            "C": "Carlos está impedido (critério objetivo) e Patrícia incorre em suspeição (critério subjetivo), tendo efeito suspensivo automático o recurso contra o indeferimento da suspeição.",
            "D": "Nenhum dos dois está impedido ou suspeito, pois as regras de impedimento e suspeição da Lei nº 9.784/1999 abrangem apenas o cônjuge e parentes de 1º grau.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. "
            "Segundo o art. 20 da Lei nº 9.784/1999, **amizade íntima** ou inimizade notória configura **suspeição** (caso de Carlos). "
            "Segundo o art. 18, II, é **impedido** de atuar o servidor cujo cônjuge, companheiro ou parente/afim até o **3º grau** (irmã = 2º grau) tenha participado como perito, testemunha ou representante (caso de Patrícia); e o art. 19, parágrafo único, prevê que a omissão do dever de comunicar o impedimento constitui **falta grave** para efeitos disciplinares. "
            "**A**, **C** e **D** invertem os conceitos ou erram o efeito do recurso (art. 21: o recurso contra indeferimento de suspeição **não** tem efeito suspensivo)."
        ),
    },
    {
        "id": "q-leg-035",
        "discipline": "legislacao",
        "module_id": "leg-05",
        "topic": "Lei nº 9.784/1999 — Prazos, Recursos, Revisão e Decadência (Arts. 24, 53, 54, 57–65)",
        "difficulty": "Difícil",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Considerando os prazos, recursos e regras de autotutela da Lei nº 9.784/1999, analise as assertivas:\n\n"
            "I. Inexistindo disposição específica, os atos do órgão ou autoridade e dos administrados devem ser praticados no prazo de 5 (cinco) dias, salvo motivo de força maior, podendo ser dilatado até o dobro mediante comprovada justificação.\n"
            "II. Salvo disposição legal específica, é de 10 (dez) dias o prazo para interposição de recurso administrativo, o qual tramitará no máximo por três instâncias administrativas e, como regra, não possui efeito suspensivo.\n"
            "III. O direito da Administração de anular os atos administrativos de que decorram efeitos favoráveis para os destinatários decai em 5 (cinco) anos, contados da data em que foram praticados, salvo comprovada má-fé.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (todas corretas). "
            "**I está correta:** literalidade do art. 24, *caput* e parágrafo único, da Lei nº 9.784/1999. "
            "**II está correta:** arts. 59 (*caput* — 10 dias), 57 (máximo 3 instâncias) e 61 (*caput* — regra sem efeito suspensivo). "
            "**III está correta:** literalidade do art. 54, *caput*, da Lei nº 9.784/1999 (prazo decadencial de 5 anos, excepcionado pela comprovada má-fé)."
        ),
    },
    {
        "id": "q-leg-036",
        "discipline": "legislacao",
        "module_id": "leg-05",
        "topic": "LDB (Lei nº 9.394/1996) — Princípios, Dever do Estado e Níveis Escolares (Arts. 3º, 4º e 21)",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "Nos termos do art. 21 da Lei de Diretrizes e Bases da Educação Nacional (Lei nº 9.394/1996), a "
            "educação escolar brasileira compõe-se de:"
        ),
        "options": {
            "A": "Quatro níveis escolares: educação infantil, ensino fundamental, ensino médio e educação superior.",
            "B": "Dois níveis escolares: educação básica (formada pela educação infantil, ensino fundamental e ensino médio) e educação superior.",
            "C": "Três níveis escolares: educação básica, educação profissional e tecnológica e educação superior.",
            "D": "Três níveis escolares: ensino fundamental obrigatório, ensino médio técnico e educação superior de graduação.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B** (literalidade do art. 21, I e II, da Lei nº 9.394/1996). "
            "A educação escolar tem apenas **2 níveis**: **Educação Básica** (composta por 3 **etapas**: infantil, fundamental e médio) e **Educação Superior**. "
            "Educação Profissional e Tecnológica (EPT), EJA e Educação Especial são **modalidades**, e não níveis escolares — erro presente em **A**, **C** e **D**."
        ),
    },
    {
        "id": "q-leg-037",
        "discipline": "legislacao",
        "module_id": "leg-05",
        "topic": "LDB (Lei nº 9.394/1996) — Educação Profissional e Tecnológica (Arts. 36-C e 39 a 42)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": (
            "A respeito da Educação Profissional e Tecnológica (EPT) na Lei nº 9.394/1996 (LDB, arts. 36-B, 36-C e "
            "39 a 42), assinale a alternativa **INCORRETA**."
        ),
        "options": {
            "A": "A educação profissional técnica de nível médio articulada na forma integrada é oferecida somente a quem já tenha concluído o ensino fundamental, na mesma instituição de ensino, efetuando-se matrícula única para cada aluno.",
            "B": "A educação profissional técnica de nível médio na forma concomitante é oferecida a quem ingresse no ensino médio ou já o esteja cursando, efetuando-se matrículas distintas para cada curso.",
            "C": "O conhecimento adquirido na educação profissional e tecnológica, inclusive no trabalho, poderá ser objeto de avaliação, reconhecimento e certificação para prosseguimento ou conclusão de estudos.",
            "D": "A educação profissional e tecnológica abrange exclusivamente os cursos técnicos de nível médio, não contemplando cursos de formação inicial e continuada nem de graduação e pós-graduação tecnológica.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (incorreta). Conforme o art. 39, § 2º, da LDB, a EPT abrange os cursos de: **I)** formação inicial e continuada ou qualificação profissional; **II)** educação profissional técnica de nível médio; e **III)** educação profissional tecnológica de **graduação e pós-graduação**. "
            "**A está correta** (art. 36-C, I). "
            "**B está correta** (art. 36-C, II). "
            "**C está correta** (art. 41 da LDB — certificação de saberes inclusive do trabalho)."
        ),
    },
    {
        "id": "q-leg-038",
        "discipline": "legislacao",
        "module_id": "leg-05",
        "topic": "LDB (Lei nº 9.394/1996) — Educação Superior (Arts. 43 a 57)",
        "difficulty": "Média",
        "style_tag": "Pegadinha de Prazo",
        "stem": (
            "Sobre a organização da Educação Superior na LDB (Lei nº 9.394/1996, arts. 43 a 57), assinale a "
            "alternativa **correta**."
        ),
        "options": {
            "A": "Na educação superior, o ano letivo regular, independente do ano civil, tem, no mínimo, duzentos dias de trabalho acadêmico efetivo, excluído o tempo reservado aos exames finais, quando houver.",
            "B": "Os cursos de graduação, pós-graduação e extensão compõem a educação superior, mas os cursos sequenciais por campo de saber pertencem exclusivamente à educação básica.",
            "C": "Nas instituições públicas de educação superior, o professor ficará obrigado ao mínimo de vinte horas semanais de aulas em sala.",
            "D": "Os diplomas de graduação expedidos por universidades estrangeiras podem ser revalidados livremente por qualquer faculdade privada brasileira.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A** (literalidade do art. 47, *caput*, da LDB — **mínimo de 200 dias**, **excluído** o tempo dos exames finais). "
            "**B está incorreta:** os cursos sequenciais por campo de saber integram a educação superior (art. 44, I). "
            "**C está incorreta:** o art. 57 da LDB fixa o mínimo de **8 (oito) horas semanais de aulas** para o professor nas instituições públicas de educação superior. "
            "**D está incorreta:** pelo art. 48, § 2º, diplomas de graduação estrangeiros são revalidados por **universidades públicas** que tenham curso do mesmo nível e área ou equivalente."
        ),
    },
    # =========================================================================
    # MÓDULO LEG-06 — NORMAS INSTITUCIONAIS DO IFFar: PDI & REGIMENTO (7 QUESTÕES)
    # =========================================================================
    {
        "id": "q-leg-039",
        "discipline": "legislacao",
        "module_id": "leg-06",
        "topic": "PDI IFFar 2019–2026 — Perfil Institucional, Sede e Estrutura Multicampi",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": (
            "De acordo com o Plano de Desenvolvimento Institucional (PDI 2019–2026) do Instituto Federal Farroupilha "
            "(IFFar) e sua estrutura multicampi, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "A Reitoria do IFFar está sediada em Porto Alegre/RS e seus campi consolidados incluem Pelotas, Bagé e Bento Gonçalves.",
            "B": "A Reitoria do IFFar está sediada em Santa Maria/RS, possuindo natureza pluricurricular e multicampi, com unidades como Alegrete, Frederico Westphalen, Jaguari, Júlio de Castilhos, Panambi, Santa Rosa, Santo Augusto, Santo Ângelo, São Borja, São Vicente do Sul e Uruguaiana.",
            "C": "O IFFar foi criado em 2008 a partir da fusão da Universidade Federal de Santa Maria (UFSM) com o CEFET de Pelotas.",
            "D": "O IFFar atua em regime de campus único em São Vicente do Sul, sendo vedada a implantação de novos campi em municípios como Caçapava do Sul, Santiago ou São Luiz Gonzaga.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. Conforme o PDI 2019–2026 e a estrutura multicampi do IFFar, a **Reitoria** fica sediada em **Santa Maria/RS**, e a instituição reúne os campi consolidados citados além das novas unidades/expansões previstas no PDI e no Edital nº 406/2026 (Caçapava do Sul, Santa Maria, Santiago e São Luiz Gonzaga). "
            "**A está incorreta:** mistura campi do IFSul (Pelotas, Bagé) e do IFRS (Porto Alegre, Bento Gonçalves). "
            "**C está incorreta:** o IFFar originou-se da integração do CEFET de São Vicente do Sul, EAF de Alegrete e UNED Júlio de Castilhos (art. 5º, XXIX, Lei nº 11.892/2008). "
            "**D está incorreta:** o IFFar é multicampi e inclui a expansão nesses municípios."
        ),
    },
    {
        "id": "q-leg-040",
        "discipline": "legislacao",
        "module_id": "leg-06",
        "topic": "PDI IFFar 2019–2026 — Missão Institucional",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "Segundo o Plano de Desenvolvimento Institucional (PDI 2019–2026) do IFFar, assinale a alternativa que "
            "corresponde fielmente à **Missão** da instituição."
        ),
        "options": {
            "A": "Ser excelência na formação de técnicos de nível médio, professores para a educação básica e demais profissionais de nível superior, por meio da interação entre ensino, pesquisa, extensão e inovação.",
            "B": "Ofertar exclusivamente cursos superiores de bacharelado e pós-graduação stricto sensu voltados ao mercado corporativo da Região Metropolitana de Porto Alegre.",
            "C": "Promover a educação profissional, científica e tecnológica, pública e gratuita, por meio do ensino, pesquisa e extensão, com foco na formação integral do cidadão e no desenvolvimento sustentável.",
            "D": "Fomentar a pesquisa básica desvinculada da extensão comunitária, priorizando a geração de receitas próprias mediante cobrança de mensalidades nos cursos de especialização.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (transcrição literal da **Missão** do IFFar no PDI 2019–2026). "
            "**A está incorreta:** corresponde à **Visão** do IFFar (pegadinha clássica de inversão entre Missão e Visão!). "
            "**B** e **D** contrariam frontalmente a natureza pública, gratuita, multicampi e indissociável de ensino, pesquisa e extensão do IFFar."
        ),
    },
    {
        "id": "q-leg-041",
        "discipline": "legislacao",
        "module_id": "leg-06",
        "topic": "PDI IFFar 2019–2026 — Visão e Valores Institucionais",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "Considerando a identidade institucional definida no PDI 2019–2026 do IFFar, analise as assertivas:\n\n"
            "I. A Visão do IFFar estabelece ser excelência na formação de técnicos de nível médio, professores para a educação básica e demais profissionais de nível superior, por meio da interação entre ensino, pesquisa, extensão e inovação.\n"
            "II. Integram os Valores institucionais do IFFar: ética, solidariedade, responsabilidade social, ambiental e econômica, comprometimento, transparência, respeito, gestão democrática e inovação.\n"
            "III. A gestão democrática e a transparência foram excluídas do rol de valores do PDI 2019–2026 por se tratarem de atribuições exclusivas dos órgãos de controle externo.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "Gabarito: **B**. "
            "**I está correta:** reproduz fielmente a **Visão** do IFFar no PDI 2019–2026. "
            "**II está correta:** lista todos os 8 **Valores** oficiais do PDI 2019–2026 (Ética, Solidariedade, Responsabilidade social/ambiental/econômica, Comprometimento, Transparência, Respeito, Gestão democrática e Inovação). "
            "**III está incorreta:** tanto a gestão democrática quanto a transparência constam expressamente nos Valores institucionais do IFFar."
        ),
    },
    {
        "id": "q-leg-042",
        "discipline": "legislacao",
        "module_id": "leg-06",
        "topic": "Regimento Geral do IFFar (Res. CONSUP nº 022/2016) — Órgãos Colegiados Superiores",
        "difficulty": "Fácil",
        "style_tag": "Lei Seca",
        "stem": (
            "Conforme o Regimento Geral do IFFar (Resolução CONSUP nº 022/2016), no que tange aos órgãos superiores "
            "da instituição, assinale a alternativa **correta**."
        ),
        "options": {
            "A": "O Conselho Superior (CONSUP) é o órgão máximo do IFFar, de caráter consultivo e deliberativo, enquanto o Colégio de Dirigentes (CD/CODIR) é órgão de caráter consultivo, de apoio ao processo decisório da Reitoria.",
            "B": "O Colégio de Dirigentes é o órgão máximo deliberativo do IFFar, competindo-lhe aprovar o PDI e o Regimento Geral sem participação estudantil ou de técnicos administrativos.",
            "C": "O Conselho Superior possui caráter estritamente consultivo, cabendo as deliberações finais exclusivamente ao Colégio de Dirigentes.",
            "D": "O Colégio de Dirigentes é composto exclusivamente pelos representantes discentes e egressos dos campi, sendo vedada a participação dos Pró-Reitores.",
        },
        "answer": "A",
        "explanation": (
            "Gabarito: **A**. Tanto na Lei nº 11.892/2008 (art. 10) quanto no Regimento Geral do IFFar (Resolução CONSUP nº 022/2016, Capítulo II), o **CONSUP** é o órgão **máximo**, de caráter **consultivo e deliberativo**, enquanto o **Colégio de Dirigentes (CD/CODIR)** é órgão de caráter **consultivo** (composto por Reitor, Pró-Reitores e Diretores-Gerais), de apoio ao processo decisório da Reitoria. "
            "**B**, **C** e **D** invertem a natureza jurídica ou a composição dos órgãos superiores."
        ),
    },
    {
        "id": "q-leg-043",
        "discipline": "legislacao",
        "module_id": "leg-06",
        "topic": "Regimento Geral do IFFar (Res. CONSUP nº 022/2016) — Pró-Reitorias (PRODIN × PROAD)",
        "difficulty": "Média",
        "style_tag": "Caso Prático",
        "stem": (
            "No âmbito da estrutura executiva central prevista no Regimento Geral do IFFar (Resolução CONSUP "
            "nº 022/2016), assinale a alternativa que associa **corretamente** a Pró-Reitoria às suas competências "
            "institucionais."
        ),
        "options": {
            "A": "A Pró-Reitoria de Administração (PROAD) é responsável exclusiva pelas políticas pedagógicas de ensino médio integrado e educação a distância.",
            "B": "A Pró-Reitoria de Extensão (PROEX) é encarregada da execução orçamentária, financeira, licitações e contratos administrativos do IFFar.",
            "C": "A Pró-Reitoria de Desenvolvimento Institucional (PRODIN) atua no planejamento estratégico institucional, na integração Reitoria–campi, na gestão de pessoas e na tecnologia da informação e comunicação.",
            "D": "O Regimento Geral do IFFar prevê dez Pró-Reitorias temáticas na Reitoria, contrariando o limite máximo de cinco Pró-Reitorias da Lei nº 11.892/2008.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C**. Na macroestrutura prevista pelo Regimento Geral do IFFar (Resolução CONSUP nº 022/2016), a **PRODIN** (Pró-Reitoria de Desenvolvimento Institucional) é responsável pelo planejamento estratégico (PDI), integração institucional, gestão de pessoas e Tecnologia da Informação e Comunicação (TIC). "
            "**A está incorreta:** políticas de ensino e EaD cabem à **PROEN**; orçamento, finanças, patrimônio, licitações e contratos cabem à **PROAD**. "
            "**B está incorreta:** atribuições financeiras/licitatórias são da **PROAD**, enquanto a **PROEX** coordena extensão, estágios e egressos. "
            "**D está incorreta:** o IFFar possui **5 Pró-Reitorias** (PROAD, PRODIN, PROEN, PROEX e PROPI), em total conformidade com o art. 11 da Lei nº 11.892/2008."
        ),
    },
    {
        "id": "q-leg-044",
        "discipline": "legislacao",
        "module_id": "leg-06",
        "topic": "Regimento Geral do IFFar (Res. CONSUP nº 022/2016) — PROEN, PROEX, PROPI e Espelhamento",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": (
            "À luz do Regimento Geral do IFFar (Resolução CONSUP nº 022/2016), analise as assertivas a seguir:\n\n"
            "I. A Pró-Reitoria de Ensino (PROEN) coordena as políticas de ensino e a organização didático-pedagógica nos diversos níveis e modalidades de oferta, incluindo a Educação a Distância.\n"
            "II. A Pró-Reitoria de Pesquisa, Pós-Graduação e Inovação (PROPI) estimula e coordena a pesquisa científica e tecnológica, a pós-graduação lato e stricto sensu e as ações de inovação e empreendedorismo.\n"
            "III. O IFFar adota o padrão de espelhamento entre as Pró-Reitorias da Reitoria e as diretorias correspondentes nos campi, promovendo descentralização e integração da gestão.\n\n"
            "Quais estão corretas?"
        ),
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Gabarito: **D** (todas corretas). "
            "**I está correta:** sintetiza as competências da **PROEN** no Título III do Regimento Geral (Res. CONSUP nº 022/2016). "
            "**II está correta:** sintetiza as competências da **PROPI** no Regimento Geral. "
            "**III está correta:** o padrão de **espelhamento** entre as Pró-Reitorias na Reitoria e as diretorias equivalentes nos campi é marca estrutural da gestão descentralizada do IFFar prevista no Regimento Geral e no PDI."
        ),
    },
    {
        "id": "q-leg-045",
        "discipline": "legislacao",
        "module_id": "leg-06",
        "topic": "Regimento Geral do IFFar (Res. CONSUP nº 022/2016) — Diretorias-Gerais e Órgãos de Assessoramento",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": (
            "Sobre as Diretorias-Gerais de Campus, os colegiados locais e os órgãos de assessoramento previstos no "
            "Regimento Geral do IFFar (Resolução CONSUP nº 022/2016), assinale a alternativa **INCORRETA**."
        ),
        "options": {
            "A": "Cada campus é administrado por uma Diretoria-Geral, incumbida de planejar, coordenar e executar as políticas institucionais na respectiva unidade em alinhamento com o PDI e o Regimento Geral.",
            "B": "A Comissão Própria de Avaliação (CPA), a Comissão Interna de Supervisão do PCCTAE (CIS), a Comissão Permanente de Pessoal Docente (CPPD) e a Comissão de Ética integram as instâncias de assessoramento e acompanhamento institucional.",
            "C": "Os regimentos internos específicos dos órgãos colegiados e comissões do IFFar prescindem de apreciação pelo Conselho Superior (CONSUP), bastando aprovação informal da diretoria de cada campus.",
            "D": "A gestão nos campi conta com Colegiado/Conselho de Campus presidido pelo respectivo Diretor-Geral, assegurando participação dos segmentos da comunidade acadêmica local.",
        },
        "answer": "C",
        "explanation": (
            "Gabarito: **C** (incorreta). Segundo o Regimento Geral do IFFar (Resolução CONSUP nº 022/2016), os órgãos colegiados e comissões específicas regem-se por regimentos internos próprios **aprovados pelo Conselho Superior (CONSUP)**, órgão máximo deliberativo da instituição — nunca por aprovação informal local. "
            "**A**, **B** e **D** refletem fielmente a estrutura descentralizada, participativa e de assessoramento estabelecida na Resolução CONSUP nº 022/2016."
        ),
    },
]
