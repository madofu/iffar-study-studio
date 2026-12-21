"""Camada pedagógica facilitadora das apostilas de Legislação — IFFar 2026 (FUNDATEC).

Fornece:
- GLOSSARIO_LEGISLACAO: tradução direta do "juridiquês", expressões em latim e siglas
  institucionais para português simples em cada um dos 6 módulos (leg-01 a leg-06).
- SECOES_LEGISLACAO: explicação facilitadora ("na prática do servidor do IFFar") e
  pergunta relâmpago de revisão ativa (10 segundos) para todas as 25 seções de Legislação.
"""

from __future__ import annotations

from typing import Dict, List

GLOSSARIO_LEGISLACAO: Dict[str, List[Dict[str, str]]] = {
    "leg-01": [
        {
            "term": "Caput",
            "pt": "Cabeça (texto principal) do artigo",
            "meaning": "É o enunciado que abre um artigo de lei, antes dos incisos (I, II, III) e dos parágrafos (§ 1º, § 2º).",
        },
        {
            "term": "Trânsito em julgado",
            "pt": "Decisão judicial definitiva",
            "meaning": "Momento em que não cabe mais nenhum recurso contra uma sentença na Justiça, tornando a decisão imutável.",
        },
        {
            "term": "Habeas Data",
            "pt": "Acesso ou correção dos próprios dados",
            "meaning": "Ação judicial gratuita usada para conhecer ou corrigir informações pessoais suas guardadas em bancos de dados públicos ou de caráter público.",
        },
        {
            "term": "Imprescritível",
            "pt": "Sem prazo de validade para punir",
            "meaning": "Crime que o Estado pode investigar e punir a qualquer tempo, mesmo décadas depois, como racismo e ação de grupos armados.",
        },
        {
            "term": "Inafiançável",
            "pt": "Sem direito a pagar fiança",
            "meaning": "Crime em que o acusado não pode pagar um valor em dinheiro para responder ao processo em liberdade provisória.",
        },
        {
            "term": "Responsabilidade objetiva",
            "pt": "O Estado indeniza sem precisar provar culpa",
            "meaning": "Se um agente público causar dano a alguém trabalhando pelo Estado, basta provar o fato e o prejuízo para o Estado indenizar — independentemente de intenção ou descuido.",
        },
        {
            "term": "Direito de regresso",
            "pt": "Cobrança de volta contra o servidor culpado",
            "meaning": "Depois de indenizar o cidadão prejudicado, o Estado pode cobrar a conta de volta do servidor, mas só se provar que ele agiu com dolo (intenção) ou culpa (descuido).",
        },
        {
            "term": "Direito público subjetivo",
            "pt": "Direito que o cidadão pode exigir na Justiça",
            "meaning": "Garantia constitucional tão forte que qualquer pessoa pode cobrar judicialmente seu cumprimento imediato pelo Estado, como uma vaga na educação básica obrigatória.",
        },
    ],
    "leg-02": [
        {
            "term": "Provimento",
            "pt": "Preenchimento de cargo público",
            "meaning": "É o ato oficial que coloca alguém em um cargo público, seja ao entrar pela primeira vez (nomeação) ou ao retornar/mudar na carreira.",
        },
        {
            "term": "Vacância",
            "pt": "Desocupação (abertura de vaga) no cargo",
            "meaning": "É o ato que deixa um cargo público livre, como ocorre na exoneração, demissão, aposentadoria, promoção ou posse em outro cargo inacumulável.",
        },
        {
            "term": "Estágio probatório",
            "pt": "Período inicial de avaliação do concursado",
            "meaning": "São os 3 primeiros anos (36 meses) de efetivo exercício em que o novo servidor é avaliado em 5 critérios (RAPID) antes de adquirir estabilidade.",
        },
        {
            "term": "Ex officio",
            "pt": "De ofício (por iniciativa da Administração)",
            "meaning": "Significa que o órgão público toma a decisão por conta própria, por dever legal ou interesse do serviço, sem precisar de requerimento do servidor.",
        },
        {
            "term": "Exoneração vs. Demissão",
            "pt": "Saída sem punição vs. desligamento punitivo",
            "meaning": "Exoneração é a saída neutra do cargo (a pedido ou por não passar no estágio probatório), enquanto demissão é uma punição disciplinar grave por infração séria.",
        },
        {
            "term": "PAD",
            "pt": "Processo Administrativo Disciplinar",
            "meaning": "Processo formal conduzido por comissão de servidores estáveis, com direito de defesa, obrigatório para aplicar suspensão acima de 30 dias, demissão, cassação ou destituição.",
        },
        {
            "term": "Prescrição",
            "pt": "Prazo limite para a Administração punir",
            "meaning": "Tempo máximo que o órgão tem, contado da data em que descobre a irregularidade, para aplicar a penalidade disciplinar (180 dias, 2 anos ou 5 anos).",
        },
        {
            "term": "Reformatio in pejus",
            "pt": "Reforma para pior",
            "meaning": "Expressão em latim que significa agravar a punição de quem pediu reexame; na revisão de PAD da Lei nº 8.112/1990, piorar a pena do servidor é proibido.",
        },
    ],
    "leg-03": [
        {
            "term": "Autarquia",
            "pt": "Entidade pública com gestão própria",
            "meaning": "Pessoa jurídica de direito público criada por lei específica para prestar serviço público com autonomia administrativa, patrimonial e financeira, exatamente como o IFFar.",
        },
        {
            "term": "Multicampi e Pluricurricular",
            "pt": "Várias cidades e vários níveis de ensino",
            "meaning": "Define que o Instituto Federal possui unidades (campi) espalhadas em diferentes municípios e oferece cursos desde o nível técnico até o doutorado.",
        },
        {
            "term": "Verticalização",
            "pt": "Trilha contínua de ensino na mesma instituição",
            "meaning": "Modelo em que o estudante pode cursar do ensino técnico ao mestrado ou doutorado na mesma área dentro do IF, otimizando laboratórios e professores.",
        },
        {
            "term": "Consultivo vs. Deliberativo",
            "pt": "Apenas opina vs. decide de verdade",
            "meaning": "Órgão consultivo recomenda e orienta sem poder de decisão final (Colégio de Dirigentes), enquanto o deliberativo vota e aprova regras vinculantes (Conselho Superior).",
        },
        {
            "term": "PCCTAE",
            "pt": "Plano de Carreira dos Técnico-Administrativos em Educação",
            "meaning": "Lei nº 11.091/2005 que define cargos, tabela salarial, progressões e incentivos dos servidores técnicos (incluindo Analista de TI) nas universidades e institutos federais.",
        },
        {
            "term": "Interstício",
            "pt": "Tempo mínimo obrigatório de espera",
            "meaning": "Período de efetivo exercício que o servidor precisa completar antes de avançar de padrão salarial (12 meses no mérito; 5 anos na aceleração por capacitação).",
        },
        {
            "term": "IQ (Incentivo à Qualificação)",
            "pt": "Adicional no salário por diploma acima do exigido",
            "meaning": "Percentual pago sobre o padrão de vencimento ao TAE que conclui escolaridade superior à exigida no edital (ex.: 30% especialização, 52% mestrado, 75% doutorado).",
        },
        {
            "term": "Lato sensu vs. Stricto sensu",
            "pt": "Especialização vs. Mestrado e Doutorado",
            "meaning": "Pós-graduação lato sensu abrange aperfeiçoamento e especialização (mínimo 360h), enquanto stricto sensu refere-se aos programas de mestrado e doutorado.",
        },
    ],
    "leg-04": [
        {
            "term": "Deontologia",
            "pt": "Conjunto de deveres éticos da profissão",
            "meaning": "Estudo e conjunto de regras morais que orientam o servidor a decidir não apenas entre o legal e o ilegal, mas principalmente entre o honesto e o desonesto.",
        },
        {
            "term": "Censura",
            "pt": "Repreensão ética formal por escrito",
            "meaning": "É a única penalidade que a Comissão de Ética do Decreto nº 1.171/1994 pode aplicar ao servidor, registrada em parecer assinado por todos os seus membros.",
        },
        {
            "term": "Improbidade administrativa",
            "pt": "Desonestidade intencional na gestão pública",
            "meaning": "Ato doloso praticado por agente público (sozinho ou com particular) que gera enriquecimento ilícito, prejuízo aos cofres públicos ou violação grave de princípios da lei.",
        },
        {
            "term": "Dolo específico",
            "pt": "Vontade consciente de produzir o resultado ilegal",
            "meaning": "Desde 2021, não existe improbidade por descuido (culpa) nem por erro comum de gestão: é obrigatório provar que o agente quis deliberadamente alcançar o fim ilícito.",
        },
        {
            "term": "Erário",
            "pt": "Cofres e recursos financeiros públicos",
            "meaning": "Dinheiro público, verbas orçamentárias e bens financeiros pertencentes ao Estado e sustentados pelos impostos pagos pela população.",
        },
        {
            "term": "Rol taxativo vs. exemplificativo",
            "pt": "Lista fechada vs. lista aberta de exemplos",
            "meaning": "Rol exemplificativo aceita condutas semelhantes não listadas (arts. 9º e 10 da LIA); rol taxativo só permite punir exatamente o que está escrito na lei (art. 11).",
        },
        {
            "term": "Prescrição intercorrente",
            "pt": "Perda do prazo durante o andamento do processo",
            "meaning": "Ocorre quando a ação judicial já foi protocolada, mas ultrapassa o prazo legal de tramitação entre um marco interruptivo e outro sem decisão definitiva.",
        },
        {
            "term": "ANPC",
            "pt": "Acordo de Não Persecução Civil",
            "meaning": "Acordo formal que o investigado pode firmar com o Ministério Público ou o ente público lesado para reparar o dano e cumprir sanções sem estender o litígio.",
        },
    ],
    "leg-05": [
        {
            "term": "Delegação vs. Avocação",
            "pt": "Passar competência vs. puxar competência",
            "meaning": "Na delegação uma autoridade transfere uma tarefa a outro órgão (mesmo sem ser subordinado); na avocação o chefe puxa temporariamente uma tarefa de um subordinado.",
        },
        {
            "term": "Impedimento vs. Suspeição",
            "pt": "Proibição objetiva vs. desconfiança subjetiva",
            "meaning": "Impedimento envolve fatos objetivos (interesse no caso, parentesco ou briga judicial) e omitir é falta grave; suspeição envolve laço afetivo (amizade íntima ou inimizade notória).",
        },
        {
            "term": "Motivação aliunde",
            "pt": "Justificativa apoiada em documento anterior",
            "meaning": "Forma válida de motivar um ato administrativo declarando concordância com os argumentos de pareceres, laudos ou decisões anteriores constantes do processo.",
        },
        {
            "term": "Autotutela",
            "pt": "Poder-dever de corrigir os próprios atos",
            "meaning": "A Administração não precisa esperar a Justiça: ela deve anular seus atos ilegais e pode revogar atos legais que deixaram de ser convenientes, respeitando direitos adquiridos.",
        },
        {
            "term": "Decadência",
            "pt": "Perda definitiva do direito pelo tempo",
            "meaning": "Prazo máximo de 5 anos que a Administração tem para anular atos que beneficiaram alguém; depois disso o ato se estabiliza, salvo se ficar provada má-fé.",
        },
        {
            "term": "Efeito suspensivo",
            "pt": "Pausa automática na execução da decisão",
            "meaning": "Trava que impede uma decisão de produzir efeitos enquanto o recurso é julgado; na Lei nº 9.784/1999, a regra é que o recurso administrativo NÃO trava a decisão.",
        },
        {
            "term": "Níveis, Etapas e Modalidades",
            "pt": "Camadas organizacionais da educação (LDB)",
            "meaning": "A educação escolar tem só 2 níveis (Básica e Superior); a Básica tem 3 etapas (Infantil, Fundamental e Médio); e modalidades (EPT, EJA, EaD, Especial) cruzam essas camadas.",
        },
        {
            "term": "EPT Integrada, Concomitante e Subsequente",
            "pt": "Os 3 formatos do ensino técnico de nível médio",
            "meaning": "Integrada une Ensino Médio e Técnico em matrícula única na mesma escola; Concomitante usa duas matrículas separadas; Subsequente é cursada após concluir o Ensino Médio.",
        },
    ],
    "leg-06": [
        {
            "term": "PDI",
            "pt": "Plano de Desenvolvimento Institucional",
            "meaning": "Documento estratégico de longo prazo (2019–2026) que funciona como o 'roadmap' oficial do IFFar, definindo Missão, Visão, Valores, metas e estrutura.",
        },
        {
            "term": "CONSUP",
            "pt": "Conselho Superior",
            "meaning": "É o órgão máximo de decisão do IFFar, com caráter consultivo e deliberativo, responsável por aprovar o PDI, o Regimento Geral, o orçamento e novos cursos.",
        },
        {
            "term": "CD / CODIR",
            "pt": "Colégio de Dirigentes",
            "meaning": "Órgão superior estritamente consultivo, formado pelo Reitor, Pró-Reitores e Diretores-Gerais dos campi, que discute e recomenda políticas para a Reitoria.",
        },
        {
            "term": "PRODIN",
            "pt": "Pró-Reitoria de Desenvolvimento Institucional",
            "meaning": "Pró-Reitoria da Reitoria do IFFar que concentra planejamento estratégico (PDI), integração com os campi, Gestão de Pessoas e Tecnologia da Informação e Comunicação (TIC).",
        },
        {
            "term": "Espelhamento estrutural",
            "pt": "Replicação da estrutura da Reitoria nos campi",
            "meaning": "Modelo organizacional em que cada campus tem diretorias locais equivalentes às Pró-Reitorias centrais (Ensino, Administração, Pesquisa/Extensão, TI), mantendo alinhamento.",
        },
        {
            "term": "CPA",
            "pt": "Comissão Própria de Avaliação",
            "meaning": "Comissão autônoma interna que conduz a autoavaliação contínua da qualidade acadêmica e administrativa do IFFar exigida pelo MEC (SINAES).",
        },
        {
            "term": "CIS e CPPD",
            "pt": "Comissões de supervisão das duas carreiras",
            "meaning": "A CIS acompanha e fiscaliza o plano de carreira dos técnico-administrativos (PCCTAE), enquanto a CPPD assessora os assuntos da carreira dos professores.",
        },
    ],
}

SECOES_LEGISLACAO: Dict[str, Dict[str, object]] = {
    # =========================================================================
    # MÓDULO LEG-01 — CONSTITUIÇÃO FEDERAL DE 1988
    # =========================================================================
    "cf-principios-fundamentais": {
        "easy_explanation": (
            "Pense nos artigos 1º a 4º como o 'arquivo de configuração raiz' do Brasil: o art. 1º diz no que o país se apoia "
            "(Fundamentos — sempre substantivos: So-Ci-Di-Va-Plu), o art. 2º separa os 3 Poderes para ninguém mandar sozinho, "
            "o art. 3º define o roadmap de metas do país (Objetivos — sempre começam com verbos no infinitivo: Con-Ga-Er-Pro) "
            "e o art. 4º dita as regras de convivência com outros países. Para um servidor do IFFar, isso significa que toda política "
            "pública de educação existe para cumprir esses objetivos — como erradicar a pobreza e promover o bem de todos sem discriminação."
        ),
        "check_question": {
            "prompt": "Qual o truque gramatical infalível para identificar os Objetivos Fundamentais (art. 3º) na prova, e qual a diferença verbal entre pobreza e desigualdades no inciso III?",
            "answer": (
                "Os Objetivos (art. 3º) sempre começam com verbos no infinitivo (Construir, Garantir, Erradicar, Promover — Con-Ga-Er-Pro). "
                "No inciso III, o objetivo é ERRADICAR a pobreza e a marginalização e REDUZIR as desigualdades sociais e regionais."
            ),
        },
    },
    "cf-direitos-garantias-sociais": {
        "easy_explanation": (
            "Os artigos 5º a 9º são o escudo do cidadão e do trabalhador contra abusos do Estado ou do empregador. "
            "Para quem atua em TI no setor público, vale notar que a própria Constituição já traz a proteção de dados pessoais inclusive em meios digitais (art. 5º, LXXIX), "
            "o acesso à informação pública e o Habeas Data gratuito para corrigir registros em sistemas governamentais. "
            "Já os remédios constitucionais funcionam como 'rotas de emergência' na Justiça: cada problema tem sua ferramenta certa (ir e vir = HC; dados pessoais = HD; direito líquido e certo = MS)."
        ),
        "check_question": {
            "prompt": "Qual a diferença entre suspender as atividades de uma associação e dissolvê-la compulsoriamente (art. 5º, XIX), e quais crimes são imprescritíveis (RAÇÃO)?",
            "answer": (
                "A suspensão exige apenas decisão judicial, enquanto a dissolução compulsória exige decisão judicial transitada em julgado. "
                "Os crimes inafiançáveis e imprescritíveis são Racismo (XLII) e Ação de grupos armados contra a ordem constitucional (XLIV)."
            ),
        },
    },
    "cf-administracao-publica": {
        "easy_explanation": (
            "O artigo 37 é o manual de operação de qualquer órgão público: diferente da iniciativa privada (onde você faz tudo que a lei não proíbe), "
            "como Analista de TI do IFFar você só pode agir com base na lei e sempre seguindo o LIMPE (Legalidade, Impessoalidade, Moralidade, Publicidade e Eficiência). "
            "Na prática, isso explica por que sistemas e sites do IFFar não podem fazer propaganda pessoal de gestores, por que a entrada no cargo exige concurso público "
            "e por que, se um erro seu em serviço lesar um cidadão, o IFFar indeniza primeiro (responsabilidade objetiva) e só cobra de você depois se provar intenção ou descuido."
        ),
        "check_question": {
            "prompt": "Quem pode exercer função de confiança vs. cargo em comissão (art. 37, V), e em quais hipóteses um servidor pode acumular dois cargos públicos remunerados?",
            "answer": (
                "Função de confiança é EXCLUSIVA de servidor efetivo; cargo em comissão reserva percentual mínimo para carreira — ambos só para direção, chefia e assessoramento. "
                "Com compatibilidade de horários, pode-se acumular: 2 de professor; 1 de professor + 1 técnico/científico; ou 2 privativos de profissionais de saúde regulamentados."
            ),
        },
    },
    "cf-servidores-estabilidade": {
        "easy_explanation": (
            "Depois de passar no concurso do IFFar e começar a trabalhar, você não ganha estabilidade no primeiro dia: ela só chega após 3 anos de efetivo exercício "
            "e aprovação em uma avaliação especial de desempenho feita por comissão. Mesmo depois de estável, o servidor não é 'intocável' — pode perder o cargo por sentença definitiva, "
            "processo administrativo com ampla defesa, avaliação periódica (quando houver lei complementar) ou corte extremo de gastos com pessoal. "
            "Se o cargo for extinto, o servidor estável não vai para a rua: fica em disponibilidade recebendo proporcionalmente ao tempo de serviço até ser aproveitado em outro cargo."
        ),
        "check_question": {
            "prompt": "Qual o tempo e a condição obrigatória para adquirir estabilidade (art. 41), e como é paga a remuneração do servidor estável posto em disponibilidade?",
            "answer": (
                "A estabilidade exige 3 anos de efetivo exercício em cargo efetivo por concurso público + avaliação especial de desempenho por comissão. "
                "Na disponibilidade (art. 41, § 3º), a remuneração é PROPORCIONAL ao tempo de serviço (nunca integral)."
            ),
        },
    },
    "cf-educacao": {
        "easy_explanation": (
            "Os artigos 205 a 214 explicam a razão constitucional de existir da Rede Federal e do IFFar: educação é direito de todos, dever do Estado e da família, "
            "e nos estabelecimentos oficiais o ensino é gratuito e guiado pela gestão democrática. "
            "Para não errar questões de números, guarde um bloco só: escola obrigatória vai dos 4 aos 17 anos, creche/pré-escola vai até os 5 anos, "
            "a União investe pelo menos 18% dos impostos (Estados e Municípios pelo menos 25%) e o Plano Nacional de Educação (PNE) vale por 10 anos."
        ),
        "check_question": {
            "prompt": "Quais são os percentuais mínimos de receita de impostos aplicados na educação (art. 212) e qual a duração do Plano Nacional de Educação — PNE (art. 214)?",
            "answer": (
                "A União deve aplicar nunca menos de 18%, e os Estados, o Distrito Federal e os Municípios devem aplicar no mínimo 25% da receita de impostos. "
                "O PNE tem duração decenal (10 anos)."
            ),
        },
    },
    # =========================================================================
    # MÓDULO LEG-02 — LEI Nº 8.112/1990 (REGIME JURÍDICO ÚNICO)
    # =========================================================================
    "rju-provimento-prazos-vacancia": {
        "easy_explanation": (
            "Acompanhe sua própria jornada ao ser aprovado no IFFar: sai a nomeação no Diário Oficial (único provimento originário), "
            "você tem 30 dias para assinar a posse (se perder o prazo, a nomeação vira 'sem efeito' — nem chega a ser exoneração) e mais 15 dias para começar a trabalhar no campus "
            "(se assinou a posse e não apareceu, aí sim é exonerado de ofício). "
            "Durante os 3 anos de estágio probatório, sua chefia avalia 5 notas do mnemônico RAPID, com homologação 4 meses antes do fim."
        ),
        "check_question": {
            "prompt": "Quais os prazos exatos de posse e exercício na Lei nº 8.112/1990, e qual a consequência jurídica diferente se o candidato perder cada um deles?",
            "answer": (
                "Posse: 30 dias da publicação do provimento — se perder, o ato é TORNADO SEM EFEITO (art. 13, § 6º). "
                "Exercício: 15 dias da posse — se perder, o servidor é EXONERADO DE OFÍCIO (art. 15, § 2º)."
            ),
        },
    },
    "rju-remocao-redistribuicao-direitos": {
        "easy_explanation": (
            "Pense na diferença entre mudar de campus dentro do IFFar e mudar para outro Instituto Federal: "
            "se você vai do Campus Alegrete para o Campus Santa Maria, você continuou no mesmo quadro (IFFar) — isso é REMOÇÃO (quem anda é a pessoa). "
            "Já se o seu cargo efetivo for transferido do IFFar para o IFRS ou para a UFSM, isso é REDISTRIBUIÇÃO (quem anda é o cargo, sempre por decisão da Administração). "
            "Nas finanças, lembre que indenizações (como diárias de viagem técnica a outro campus) só reembolsam custos e nunca incorporam ao salário; "
            "e no estágio probatório você ainda não pode tirar licença capacitação nem licença para interesses particulares."
        ),
        "check_question": {
            "prompt": "Qual a diferença central entre Remoção (art. 36) e Redistribuição (art. 37), e quais os prazos da licença capacitação e das concessões por casamento/falecimento?",
            "answer": (
                "Remoção desloca o SERVIDOR no mesmo quadro (a pedido ou de ofício); Redistribuição desloca o CARGO para outro órgão/entidade do mesmo Poder (sempre de ofício). "
                "Licença capacitação: até 3 meses remunerados a cada 5 anos (não acumuláveis); casamento ou falecimento de familiar listado: 8 dias consecutivos."
            ),
        },
    },
    "rju-deveres-proibicoes-responsabilidades": {
        "easy_explanation": (
            "No dia a dia de TI no IFFar, o Regime Disciplinar separa o que é dever (como cumprir ordens legais, manter sigilo de bancos de dados e reportar falhas graves) "
            "do que é proibido — e o nível de gravidade muda tudo: pequenas faltas de rotina dão advertência, enquanto usar servidores ou equipamentos da rede para projetos particulares, "
            "aceitar propina ou administrar empresa privada leva direto à demissão (atenção: você PODE ser sócio cotista/acionista, só não pode ser gerente ou administrador!). "
            "Se uma falta também for crime, os processos correm separados: ser absolvido no juiz criminal por 'falta de provas' não livra você da punição no IFFar."
        ),
        "check_question": {
            "prompt": "Em que única situação a absolvição criminal afasta a responsabilidade administrativa do servidor (art. 126), e o servidor federal pode ser sócio de empresa privada?",
            "answer": (
                "Apenas quando a absolvição criminal negar a EXISTÊNCIA DO FATO ou a sua AUTORIA (falta de provas não afasta!). "
                "O servidor PODE ser acionista, cotista ou comanditário de empresa privada — o que é proibido sob pena de demissão é participar da gerência ou administração (art. 117, X)."
            ),
        },
    },
    "rju-penalidades-prescricao-pad": {
        "easy_explanation": (
            "A escada disciplinar da Lei nº 8.112/1990 tem 6 degraus proporcionais, e o rito de apuração cresce com a gravidade: "
            "uma sindicância (30 + 30 dias) só pode aplicar advertência ou suspensão de até 30 dias; passou disso — ou envolveu demissão — o PAD é obrigatório "
            "(comissão de 3 servidores estáveis, 60 + 60 dias + 20 para julgar). "
            "Se o servidor sumir por mais de 30 dias seguidos é abandono de cargo; se faltar 60 dias picados em 12 meses é inassiduidade habitual — ambos julgados no PAD sumário (2 estáveis). "
            "E o relógio da prescrição só começa a rodar no dia em que a chefia descobre o fato, não no dia em que ele aconteceu!"
        ),
        "check_question": {
            "prompt": "Quais são os 3 prazos de prescrição do art. 142, a partir de quando eles começam a contar, e qual a diferença entre abandono de cargo e inassiduidade habitual?",
            "answer": (
                "Prescrição: 5 anos (demissão/cassação/destituição), 2 anos (suspensão) e 180 dias (advertência), contados da data em que o fato SE TORNOU CONHECIDO. "
                "Abandono = ausência intencional > 30 dias consecutivos; inassiduidade habitual = 60 dias interpolados em 12 meses."
            ),
        },
    },
    # =========================================================================
    # MÓDULO LEG-03 — LEI Nº 11.892/2008 & LEI Nº 11.091/2005 (PCCTAE)
    # =========================================================================
    "ifs-natureza-finalidades-objetivos": {
        "easy_explanation": (
            "A Lei nº 11.892/2008 explica o que torna o IFFar diferente de uma universidade tradicional: ele é uma autarquia federal multicampi "
            "que tem a mesma autonomia de universidade para cursos superiores e registro de diplomas, mas foi criado para atender do ensino técnico à pós-graduação "
            "conectado às necessidades da região. Para impedir que os Institutos Federais abandonassem o ensino técnico ou a formação de professores, "
            "a lei travou uma regra matemática rígida nas vagas: no mínimo 50% para técnico de nível médio (preferencialmente integrado) e no mínimo 20% para licenciaturas."
        ),
        "check_question": {
            "prompt": "Quais são os dois percentuais mínimos obrigatórios de vagas do art. 8º da Lei nº 11.892/2008, e a qual instituição os IFs são equiparados para regulação de cursos superiores?",
            "answer": (
                "Mínimo de 50% das vagas para educação profissional técnica de nível médio (prioritariamente integrada) e mínimo de 20% para licenciaturas e formação pedagógica. "
                "Para regulação, avaliação e supervisão da educação superior, os IFs são equiparados às universidades federais (art. 2º, § 1º)."
            ),
        },
    },
    "ifs-estrutura-governanca": {
        "easy_explanation": (
            "Imagine a governança do IFFar em dois órgãos colegiados no topo: o Conselho Superior (CONSUP) é o 'parlamento' que realmente decide (consultivo e deliberativo), "
            "enquanto o Colégio de Dirigentes (CD) é a 'reunião de diretoria' que apenas opina e aconselha (só consultivo). "
            "No comando executivo ficam o Reitor e 5 Pró-Reitores, e cada campus tem um Diretor-Geral — todos eleitos com voto paritário (1/3 professores, 1/3 TAEs, 1/3 alunos) para 4 anos, podendo se reeleger 1 vez. "
            "Detalhe de ouro para você, futuro Analista de TI (TAE nível superior): com 5 anos de casa você PODE ser Pró-Reitor e Diretor-Geral de campus, mas NÃO pode concorrer a Reitor (vaga exclusiva de docente)."
        ),
        "check_question": {
            "prompt": "Um Analista de TI (TAE nível superior) com 6 anos de IFFar e doutorado pode ser Pró-Reitor, Diretor-Geral de campus ou Reitor?",
            "answer": (
                "Pode ser nomeado Pró-Reitor (art. 11, § 1º) e candidatar-se a Diretor-Geral de campus (art. 13, § 1º), "
                "mas NÃO pode candidatar-se a Reitor, pois o art. 12, § 1º restringe o cargo exclusivamente a docentes."
            ),
        },
    },
    "pcctae-estrutura-atribuicoes": {
        "easy_explanation": (
            "A Lei nº 11.091/2005 é a lei do seu próprio contracheque e da sua carreira no IFFar: ela divide os cargos técnico-administrativos nos níveis A, B, C, D e E, "
            "e o Analista de TI está no topo dessa escada (Nível E — nível superior). "
            "Seu papel legal vai muito além de 'dar suporte burocrático': o art. 8º prevê que os TAEs planejam, organizam, executam e avaliam o apoio técnico ao ensino, à pesquisa e à extensão. "
            "E com a atualização da Lei nº 14.695/2023, se você atuar em projetos de pesquisa, desenvolvimento, inovação ou intercâmbio no IFFar, a instituição agora pode conceder bolsas a você!"
        ),
        "check_question": {
            "prompt": "Em qual nível de classificação do PCCTAE fica o cargo de Analista de TI, e o que a Lei nº 14.695/2023 autorizou no art. 3º, parágrafo único da Lei nº 11.091/2005?",
            "answer": (
                "O cargo de Analista de TI pertence ao Nível de Classificação E (nível superior). "
                "A Lei nº 14.695/2023 autorizou as IFEs a concederem bolsas de pesquisa, desenvolvimento, inovação e intercâmbio aos TAEs efetivamente envolvidos nessas atividades."
            ),
        },
    },
    "pcctae-desenvolvimento-iq-2025": {
        "easy_explanation": (
            "Atenção total aqui, porque a Lei nº 15.141/2025 mudou a vida financeira dos TAEs e derruba quem estuda por apostila velha! "
            "Agora a tabela salarial tem 19 padrões lineares (acabou a grade antiga de 4 níveis × 16 padrões), você sobe 1 padrão por mérito todo ano (12 meses, e não mais 18!) "
            "e ganha aceleração por capacitação a cada 5 anos cumprindo a carga horária do seu nível (150h no Nível E). "
            "E o melhor no Incentivo à Qualificação (art. 12-A): acabou a briga sobre o curso ter 'relação direta ou indireta' com TI — qualquer especialização (≥ 360h) dá 30%, mestrado dá 52% e doutorado dá 75%, valendo sempre o maior título (não acumula)."
        ),
        "check_question": {
            "prompt": "Após a Lei nº 15.141/2025, quantos padrões tem o PCCTAE, qual o interstício da progressão por mérito e quais os percentuais de IQ para Especialização, Mestrado e Doutorado?",
            "answer": (
                "São 19 padrões de vencimento e progressão por mérito a cada 12 meses (art. 10-B). "
                "No IQ (art. 12-A, sem exigir relação direta/indireta): Especialização (≥ 360h) = 30%, Mestrado = 52% e Doutorado = 75% (não acumuláveis)."
            ),
        },
    },
    # =========================================================================
    # MÓDULO LEG-04 — ÉTICA, IMPROBIDADE (PÓS-2021) E PREVENÇÃO AO ASSÉDIO
    # =========================================================================
    "etica-decreto-1171": {
        "easy_explanation": (
            "O Código de Ética do Decreto nº 1.171/1994 funciona como um código de conduta moral do Executivo Federal: não basta cumprir a lei no limite mínimo, "
            "o servidor precisa agir com honestidade, respeito ao cidadão e cuidado com o tempo do usuário (deixar pessoas mofando em filas ou atrasar soluções sem motivo é considerado grave dano moral!). "
            "Lembre também que sua conduta ética vale até fora do expediente quando afeta o conceito da função, e alcança até estagiários e voluntários sem salário. "
            "Se houver infração ética, a Comissão de Ética do IFFar tem um único martelo: ela só pode aplicar a pena de CENSURA (nunca suspensão ou demissão)."
        ),
        "check_question": {
            "prompt": "Qual é a ÚNICA penalidade que a Comissão de Ética do Decreto nº 1.171/1994 pode aplicar, como ela é formalizada e o Código se aplica a voluntários sem remuneração?",
            "answer": (
                "A única penalidade é a CENSURA, fundamentada em parecer assinado por todos os integrantes da Comissão, com ciência do faltoso (inc. XXII). "
                "Sim, aplica-se inclusive a quem presta serviços sem retribuição financeira (inc. XXIV)."
            ),
        },
    },
    "improbidade-elementos-categorias": {
        "easy_explanation": (
            "A Lei de Improbidade (Lei nº 8.429/1992) pune atos graves de desonestidade na Administração, mas a reforma de 2021 (Lei nº 14.230) subiu muito a régua para condenar alguém: "
            "hoje NÃO existe mais improbidade por descuido ou erro técnico (acabou a modalidade culposa!). "
            "Para haver improbidade em qualquer das 3 categorias — enriquecimento ilícito (art. 9º), dano ao erário (art. 10) ou violação de princípios (art. 11) — "
            "é preciso provar DOLO ESPECÍFICO, isto é, intenção livre e consciente de produzir o resultado ilegal; e no art. 11 a lista de condutas virou fechada (rol taxativo)."
        ),
        "check_question": {
            "prompt": "Após a Lei nº 14.230/2021, ainda existe improbidade administrativa culposa no art. 10 (prejuízo ao erário), e qual dos 3 artigos (9º, 10 ou 11) possui rol taxativo?",
            "answer": (
                "Não existe mais improbidade culposa em nenhuma categoria: todas exigem DOLO ESPECÍFICO (art. 1º, §§ 1º e 2º). "
                "Apenas o art. 11 (violação aos princípios) passou a ter rol TAXATIVO; os arts. 9º e 10 continuam exemplificativos."
            ),
        },
    },
    "improbidade-sancoes-prescricao-legitimidade": {
        "easy_explanation": (
            "Para memorizar as punições da Nova LIA (art. 12) sem sofrer, compare os 3 degraus de gravidade: "
            "enriquecimento ilícito (art. 9º) é o mais pesado (teto de 14 anos), prejuízo ao erário (art. 10) vem logo abaixo (teto de 12 anos), "
            "e violação de princípios (art. 11) ficou bem mais branda — NÃO tira o cargo nem suspende direitos políticos, aplicando só multa (até 24× a remuneração) e proibição de contratar (até 4 anos). "
            "Na prescrição, o relógio geral é de 8 anos a partir do fato (não mais do fim do mandato!), mas o STF derrubou o corte pela metade na prescrição intercorrente (manteve 8 anos inteiros com teto de 20 anos) "
            "e garantiu que tanto o Ministério Público quanto o órgão lesado podem processar."
        ),
        "check_question": {
            "prompt": "Quais sanções do art. 12 NÃO se aplicam ao art. 11 (princípios), qual o prazo geral de prescrição do art. 23 e quem pode propor a ação segundo o STF?",
            "answer": (
                "No art. 11 não se aplicam perda da função pública, suspensão de direitos políticos nem perda de bens (apenas multa até 24× a remuneração e proibição de contratar até 4 anos). "
                "Prescrição geral: 8 anos da ocorrência do fato; legitimidade ativa: concorrente do Ministério Público e da pessoa jurídica lesada (STF ADIs 7.042/7.043)."
            ),
        },
    },
    "assedio-lei-14540": {
        "easy_explanation": (
            "A Lei nº 14.540/2023 criou um programa obrigatório em toda a Administração Pública (federal, estadual, distrital e municipal — inclusive no IFFar) "
            "para prevenir, capacitar e combater o assédio e a violência sexual no ambiente de trabalho e de ensino. "
            "Na prática do servidor, o órgão precisa divulgar canais sigilosos de denúncia, oferecer acompanhamento psicológico, promover capacitações obrigatórias (presenciais ou a distância) "
            "e guardar a lista de frequência dessas capacitações por 5 anos. Além disso, quem denunciar, testemunhar ou ajudar na apuração tem proteção legal contra qualquer tipo de retaliação."
        ),
        "check_question": {
            "prompt": "Por quantos anos o órgão deve guardar os registros de frequência das capacitações da Lei nº 14.540/2023 (art. 7º), e quem é protegido contra retaliações (art. 5º, § 2º)?",
            "answer": (
                "Os registros de frequência das capacitações devem ser arquivados por 5 anos (em meio físico ou eletrônico). "
                "A proteção e apuração contra retaliações alcançam vítimas, testemunhas e auxiliares em investigações ou processos."
            ),
        },
    },
    # =========================================================================
    # MÓDULO LEG-05 — LEI Nº 9.784/1999 (PAF) & LDB (LEI Nº 9.394/1996)
    # =========================================================================
    "paf-principios-direitos-competencia": {
        "easy_explanation": (
            "A Lei nº 9.784/1999 é o 'protocolo padrão' de como tramita qualquer pedido ou processo administrativo federal (no SUAP do IFFar, por exemplo, quando você pede um benefício ou responde a uma notificação). "
            "Ela adota o formalismo moderado (não exige burocracia inútil nem advogado obrigatório) e proíbe a Administração de mudar de interpretação para prejudicar atos antigos. "
            "Sobre quem pode assinar o quê, guarde a regra do CE-NO-RA (art. 13): delegar uma tarefa é normal — até para quem não é seu subordinado —, "
            "mas nunca se pode delegar Competência Exclusiva, atos Normativos ou decisão de Recursos Administrativos."
        ),
        "check_question": {
            "prompt": "Quais são as 3 matérias indelegáveis do art. 13 (CE-NO-RA) da Lei nº 9.784/1999, e a delegação exige subordinação hierárquica?",
            "answer": (
                "Não podem ser delegados: atos de caráter NOrmativo, decisão de Recursos Administrativos e matérias de Competência Exclusiva (CE-NO-RA). "
                "A delegação NÃO exige subordinação hierárquica (art. 12); quem exige hierarquia é a avocação (art. 15)."
            ),
        },
    },
    "paf-impedimento-prazos-anulacao": {
        "easy_explanation": (
            "Se você participar de uma comissão de licitação de TI ou de análise de processo no IFFar e tiver parente até 3º grau ou interesse direto na causa, "
            "está IMPEDIDO (regra objetiva: ficar quieto é falta grave!); se tiver amizade íntima ou inimizade notória, é caso de SUSPEIÇÃO. "
            "Quanto aos atos já praticados, o órgão pode se autocorrigir (autotutela): ato ilegal deve ser anulado, e ato legal que perdeu utilidade pode ser revogado — "
            "mas, se um ato deu benefício a alguém de boa-fé, a Administração tem prazo fatal de 5 anos para anular (decadência). "
            "Nos recursos, o prazo padrão é 10 dias, vai no máximo a 3 instâncias e pode até piorar a situação de quem recorreu (diferente da revisão, que nunca pode agravar!)."
        ),
        "check_question": {
            "prompt": "Qual o prazo de decadência para a Administração anular atos favoráveis (art. 54), qual o prazo do recurso administrativo (art. 59) e em qual deles cabe reformatio in pejus?",
            "answer": (
                "A decadência para anular atos favoráveis é de 5 anos, salvo comprovada má-fé. "
                "O recurso administrativo tem prazo de 10 dias e ADMITE agravamento (reformatio in pejus, art. 64, § único, após ciência), enquanto na revisão o agravamento é PROIBIDO (art. 65, § único)."
            ),
        },
    },
    "ldb-principios-niveis-modalidades": {
        "easy_explanation": (
            "A LDB (Lei nº 9.394/1996) organiza toda a arquitetura da educação brasileira como uma árvore limpa que a banca adora bagunçar: "
            "na raiz existem APENAS 2 NÍVEIS (Educação Básica e Educação Superior). A Educação Básica se abre em 3 ETAPAS (Infantil até 5 anos, Fundamental de 9 anos e Médio de no mínimo 3 anos). "
            "Todo o resto — EPT (o coração do IFFar!), EJA, EaD, Educação Especial e Educação Bilíngue de Surdos — são MODALIDADES transversais, nunca 'níveis'. "
            "Detalhe de TI recente na LDB: a Lei nº 14.533/2023 incluiu a educação digital e conectividade em alta velocidade no dever do Estado (art. 4º, XII)."
        ),
        "check_question": {
            "prompt": "Quantos e quais são os NÍVEIS da educação escolar no art. 21 da LDB, e a Educação Profissional e Tecnológica (EPT) é um nível, uma etapa ou uma modalidade?",
            "answer": (
                "São apenas 2 níveis: Educação Básica (formada pelas etapas Infantil, Fundamental e Médio) e Educação Superior. "
                "A EPT não é nível nem etapa — é uma MODALIDADE que se integra aos diferentes níveis e etapas."
            ),
        },
    },
    "ldb-ept-educacao-superior": {
        "easy_explanation": (
            "Nos cursos ofertados pelo IFFar, a LDB explica exatamente como o ensino técnico conversa com o ensino médio: "
            "no formato Integrado o aluno faz tudo junto com matrícula única no IFFar; no Concomitante ele tem duas matrículas separadas; e no Subsequente já concluiu o ensino médio. "
            "Além disso, saberes aprendidos na prática do trabalho podem ser avaliados e certificados (art. 41). "
            "Já na Educação Superior, o calendário acadêmico precisa ter no mínimo 200 dias letivos efetivos SEM contar os dias de exames finais, e o professor de instituição pública dá no mínimo 8 horas semanais de aula."
        ),
        "check_question": {
            "prompt": "Os 200 dias mínimos do ano letivo na Educação Superior (art. 47) incluem ou excluem os exames finais, e qual a diferença de matrícula entre técnico Integrado e Concomitante?",
            "answer": (
                "Os 200 dias letivos EXCLUEM o tempo reservado aos exames finais (art. 47). "
                "No curso técnico Integrado há matrícula ÚNICA na mesma instituição; no Concomitante existem matrículas DISTINTAS para o ensino médio e o técnico (art. 36-C)."
            ),
        },
    },
    # =========================================================================
    # MÓDULO LEG-06 — NORMAS INSTITUCIONAIS DO IFFar (PDI & REGIMENTO GERAL)
    # =========================================================================
    "iffar-perfil-multicampi": {
        "easy_explanation": (
            "Conhecer o mapa do IFFar ajuda tanto na prova quanto na escolha da sua lotação: criado em 2008 pela junção do CEFET de São Vicente do Sul, "
            "da Escola Agrotécnica de Alegrete e da UNED de Júlio de Castilhos, o IFFar instalou sua Reitoria em Santa Maria/RS e se espalhou pela metade oeste, centro, missões e noroeste gaúchos. "
            "Hoje reúne 11 campi consolidados mais as unidades de expansão do edital (Caçapava do Sul, Santa Maria, Santiago e São Luiz Gonzaga). "
            "O PDI 2019–2026 é o plano estratégico coletivo que guia todas essas unidades em metas, infraestrutura e gestão de pessoas."
        ),
        "check_question": {
            "prompt": "Em qual município fica a sede da Reitoria do IFFar, e quais foram as 3 instituições originais integradas pela Lei nº 11.892/2008 para criá-lo?",
            "answer": (
                "A Reitoria do IFFar está sediada em Santa Maria/RS. "
                "Ele nasceu da integração do CEFET de São Vicente do Sul, da Escola Agrotécnica Federal de Alegrete e da UNED de Júlio de Castilhos (art. 5º, XXIX)."
            ),
        },
    },
    "iffar-missao-visao-valores": {
        "easy_explanation": (
            "Missão, Visão e Valores costumam cair de forma literal na FUNDATEC, mas com um gatilho visual você nunca confunde: "
            "a MISSÃO começa com 'Promover...' (o que o IFFar faz hoje: educação pública e gratuita por meio do tripé ensino, pesquisa e extensão, focando formação integral e desenvolvimento sustentável). "
            "A VISÃO começa com 'Ser excelência...' (aonde o IFFar quer chegar: excelência em técnicos, professores e nível superior, acrescentando a palavra INOVAÇÃO ao tripé). "
            "Já os 8 Valores formam a bússola ética e participativa do servidor no dia a dia."
        ),
        "check_question": {
            "prompt": "Qual palavra-chave diferencia o início da Missão do início da Visão do IFFar no PDI 2019–2026, e qual termo é acrescentado ao tripé ensino-pesquisa-extensão na Visão?",
            "answer": (
                "A Missão começa com 'Promover a educação profissional...' e a Visão começa com 'Ser excelência na formação...'. "
                "Na Visão, além de ensino, pesquisa e extensão, é acrescentada a palavra INOVAÇÃO."
            ),
        },
    },
    "iffar-regimento-colegiados": {
        "easy_explanation": (
            "O Regimento Geral (Resolução CONSUP nº 022/2016) detalha como o poder funciona dentro do IFFar na prática. "
            "No topo continua a mesma dupla da Lei dos IFs: o CONSUP é o órgão máximo que delibera e aprova as regras (inclusive o próprio Regimento, o PDI e novos cursos), "
            "enquanto o Colégio de Dirigentes (CD/CODIR) apenas assessora e recomenda como órgão consultivo. "
            "Abaixo deles, a gestão participativa ganha corpo com os Conselhos de Campus e comissões permanentes que você vai cruzar na carreira: CPA (autoavaliação), CIS (sua carreira TAE!), CPPD (docentes), Comissão de Ética, Ouvidoria e Auditoria Interna."
        ),
        "check_question": {
            "prompt": "No Regimento Geral do IFFar (Res. CONSUP nº 022/2016), qual a diferença de natureza entre o CONSUP e o Colégio de Dirigentes (CD/CODIR), e qual comissão fiscaliza o PCCTAE?",
            "answer": (
                "O CONSUP é o órgão máximo, de caráter consultivo e DELIBERATIVO; o Colégio de Dirigentes (CD/CODIR) tem caráter estritamente CONSULTIVO. "
                "A comissão que acompanha e fiscaliza o plano de carreira TAE é a CIS (Comissão Interna de Supervisão do PCCTAE)."
            ),
        },
    },
    "iffar-reitoria-proreitorias-campi": {
        "easy_explanation": (
            "Na estrutura executiva da Reitoria do IFFar existem exatamente 5 Pró-Reitorias — e uma delas merece um alerta especial para quem vai fazer prova de Analista de TI: "
            "a PRODIN (Desenvolvimento Institucional) é a casa histórica do planejamento estratégico (PDI), da Gestão de Pessoas e da Tecnologia da Informação (TIC), enquanto a PROAD cuida de dinheiro, compras, licitações e contratos! "
            "As outras três cuidam das áreas-fim acadêmicas: PROEN (Ensino), PROEX (Extensão e estágios) e PROPI (Pesquisa, Pós-Graduação e Inovação). "
            "Nos campi, as diretorias locais seguem o princípio do espelhamento para replicar essa estrutura com autonomia operacional."
        ),
        "check_question": {
            "prompt": "Quais são as 5 Pró-Reitorias do IFFar (siglas), e qual delas concentra Planejamento (PDI), Gestão de Pessoas e TIC no Regimento Geral?",
            "answer": (
                "São 5 Pró-Reitorias: PROAD, PRODIN, PROEN, PROEX e PROPI. "
                "A que concentra Planejamento Estratégico (PDI), Gestão de Pessoas e Tecnologia da Informação e Comunicação (TIC) é a PRODIN (Pró-Reitoria de Desenvolvimento Institucional)."
            ),
        },
    },
}

__all__ = ["GLOSSARIO_LEGISLACAO", "SECOES_LEGISLACAO"]
