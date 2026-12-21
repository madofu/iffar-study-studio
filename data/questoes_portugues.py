"""
Banco de Questões de Língua Portuguesa — Concurso IFFar Edital nº 406/2026 (Banca FUNDATEC).

30 questões inéditas (`q-pt-001` a `q-pt-030`), distribuídas pelos 4 módulos
(`pt-01`, `pt-02`, `pt-03`, `pt-04`), rigorosamente no padrão de 4 alternativas
(A, B, C, D) da FUNDATEC e comentadas conforme Bechara, Cegalla, Cunha & Cintra,
Celso Pedro Luft, Ingedore Villaça Koch, Luiz Antônio Marcuschi e Fiorin & Savioli.
"""

from __future__ import annotations

from typing import Dict, List

QUESTOES_PORTUGUES: List[Dict] = [
    # =========================================================================
    # MÓDULO PT-01 — INTERPRETAÇÃO, IMPLÍCITOS, GÊNEROS/TIPOS, COESÃO/COERÊNCIA
    # (7 questões: q-pt-001 a q-pt-007)
    # =========================================================================
    {
        "id": "q-pt-001",
        "discipline": "portugues",
        "module_id": "pt-01",
        "topic": "Compreensão, Inferência e Fato vs. Opinião",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC — Texto curto",
        "stem": """Leia o texto abaixo para responder à questão.

> Nos últimos cinco anos, a digitalização dos processos administrativos nas instituições federais de ensino acelerou-se de forma decisiva. Levantamento divulgado em 2025 indicou que 78% dos protocolos acadêmicos já tramitam exclusivamente em meio eletrônico, reduzindo o consumo anual de papel em mais de 40 toneladas.
>
> Embora os números sejam animadores, a verdadeira modernização do serviço público ainda exige investimento contínuo na capacitação dos servidores e na acessibilidade das interfaces. Sem esse cuidado, corre-se o risco de substituir a burocracia física por uma barreira digital igualmente excludente.

Com base rigorosamente nas informações do texto, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O trecho '78% dos protocolos acadêmicos já tramitam exclusivamente em meio eletrônico' expressa uma opinião do autor, enquanto 'a verdadeira modernização ainda exige investimento contínuo' apresenta um fato estatístico.",
            "B": "Depreende-se do texto que a informatização dos protocolos, isoladamente, não assegura a plena modernização nem elimina o risco de exclusão no atendimento público.",
            "C": "Segundo o levantamento mencionado no texto, 100% das instituições federais de ensino extinguiram completamente o uso de papel em seus processos administrativos.",
            "D": "O autor defende que o retorno aos formulários impressos seria preferível à adoção de sistemas eletrônicos enquanto houver dificuldades de acessibilidade.",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **B (Correta):** No 2º parágrafo, o autor afirma que, embora os números sejam animadores, a verdadeira modernização ainda exige capacitação de servidores e acessibilidade das interfaces, sob pena de criar uma *'barreira digital igualmente excludente'*. Infere-se legitimamente que digitalizar, por si só, não basta.
- **A (Incorreta):** Inverte **fato** e **opinião**. O dado estatístico (`78%`) é um **fato** verificável; a avaliação de que a *'verdadeira modernização ainda exige investimento contínuo'* expressa **opinião** (juízo de valor do autor).
- **C (Incorreta):** **Extrapolação / contradição.** O texto registra `78%` dos protocolos e redução de mais de 40 toneladas, e não `100%` nem extinção total do papel.
- **D (Incorreta):** **Extrapolação.** Em nenhum momento o autor propõe retornar ao papel; ele defende investir em capacitação e acessibilidade.""",
    },
    {
        "id": "q-pt-002",
        "discipline": "portugues",
        "module_id": "pt-01",
        "topic": "Pressupostos e Subentendidos (Fiorin & Savioli)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Leia o período abaixo, extraído de um relatório de gestão institucional:

> *"Embora o portal acadêmico **ainda** apresente lentidão pontual nos períodos de rematrícula, o setor **deixou de** utilizar planilhas manuais para consolidar as notas finais."*

Considerando a teoria dos sentidos implícitos de Fiorin & Savioli, assinale a alternativa que apresenta **pressupostos** linguisticamente marcados no período.""",
        "options": {
            "A": "A lentidão do portal acadêmico será definitivamente solucionada no próximo semestre, pois a equipe de TI pretende trocar os servidores.",
            "B": "As planilhas manuais causavam erros graves de lançamento de notas e geravam insatisfação entre os docentes do campus.",
            "C": "A lentidão pontual nos períodos de rematrícula já existia anteriormente, e o setor utilizava planilhas manuais para consolidar as notas finais antes da mudança.",
            "D": "Os estudantes preferem realizar a rematrícula presencialmente sempre que o portal acadêmico apresenta instabilidade.",
        },
        "answer": "C",
        "explanation": """**Gabarito: C.**

Segundo **Fiorin & Savioli**, o **pressuposto** decorre de marcas linguísticas explícitas no enunciado e não pode ser negado sem contradição:
- **C (Correta):** O advérbio **`ainda`** pressupõe continuidade de um estado anterior (a lentidão já ocorria antes), e a locução verbal de mudança de estado **`deixou de`** pressupõe que, anteriormente, o setor utilizava planilhas manuais.
- **A (Incorreta):** Projeção futura sem respaldo linguístico na frase (extrapolação).
- **B (Incorreta):** No máximo poderia ser cogitada como hipótese/subentendido contextual, mas não há gatilho linguístico que imponha a existência de erros graves ou insatisfação docente.
- **D (Incorreta):** Extrapolação sem qualquer apoio no período.""",
    },
    {
        "id": "q-pt-003",
        "discipline": "portugues",
        "module_id": "pt-01",
        "topic": "Gêneros Textuais vs. Tipos Textuais (Marcuschi)",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Leia o fragmento abaixo:

> **Orientações para Solicitação de Diploma Digital**
> 1. Acesse o sistema acadêmico com seu CPF e senha institucional.
> 2. Selecione o menu *"Requerimentos"* e clique em *"Emissão de Diploma"*.
> 3. Confira atentamente seus dados pessoais antes de confirmar o envio.
> 4. Acompanhe o andamento do protocolo pelo código gerado na tela.

À luz das concepções de **Luiz Antônio Marcuschi** sobre gêneros e tipos textuais, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O fragmento pertence a um gênero textual instrucional (guia/tutorial de procedimentos) no qual predomina o tipo textual injuntivo, evidenciado pelo emprego recorrente de verbos no modo imperativo.",
            "B": "O fragmento constitui o tipo textual 'tutorial', que é um conjunto aberto de sequências narrativas voltadas para o relato cronológico de eventos já concluídos.",
            "C": "Por não apresentar adjetivos nem opinião do autor, o texto classifica-se como pertencente ao gênero textual dissertativo-argumentativo.",
            "D": "De acordo com Marcuschi, gênero textual e tipo textual são sinônimos perfeitos, ambos restritos a cinco categorias fixas na língua portuguesa.",
        },
        "answer": "A",
        "explanation": """**Gabarito: A.**

- **A (Correta):** Para **Marcuschi**, **gêneros textuais** são realizações sócio-históricas concretas (como *guia, tutorial, manual, edital*), enquanto **tipos textuais** são sequências linguísticas limitadas (~5). Os verbos no imperativo (*acesse, selecione, clique, confira, acompanhe*) caracterizam o **tipo textual injuntivo**.
- **B (Incorreta):** *Tutorial* é **gênero**, não tipo textual; além disso, não há narração de eventos passados.
- **C (Incorreta):** *Dissertativo-argumentativo* é **tipo** (e não gênero) textual, e o trecho não defende tese persuasiva.
- **D (Incorreta):** Marcuschi distingue rigorosamente os conceitos: **tipos** são limitados (~5); **gêneros** são inúmeros e historicamente variáveis.""",
    },
    {
        "id": "q-pt-004",
        "discipline": "portugues",
        "module_id": "pt-01",
        "topic": "Coesão Referencial (Anáfora, Catáfora e Demonstrativos)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC — Texto curto",
        "stem": """Leia o trecho a seguir:

> A escolha entre **plataformas de código aberto** e **soluções proprietárias** costuma gerar debates técnicos nas universidades públicas: **estas** frequentemente oferecem suporte contratual imediato, enquanto **aquelas** ampliam a autonomia tecnológica da instituição a longo prazo. Diante desse cenário, vários institutos federais passaram a exigir padrões abertos de interoperabilidade em suas licitações. **Tal medida** evita a dependência exclusiva de um único fornecedor.

Considerando os mecanismos de coesão referencial (Ingedore Villaça Koch e gramática normativa), os termos destacados **estas**, **aquelas** e **Tal medida** retomam, respectiva e corretamente:""",
        "options": {
            "A": "plataformas de código aberto — soluções proprietárias — o debate técnico nas universidades públicas.",
            "B": "soluções proprietárias — universidades públicas — a oferta de suporte contratual imediato.",
            "C": "plataformas de código aberto — institutos federais — a dependência exclusiva de um único fornecedor.",
            "D": "soluções proprietárias — plataformas de código aberto — a exigência de padrões abertos de interoperabilidade nas licitações.",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

- **D (Correta):** Na coesão referencial com dois antecedentes explícitos (**plataformas de código aberto** e **soluções proprietárias**), o demonstrativo **`estas`** retoma o termo **mais próximo** (*soluções proprietárias*) e **`aquelas`** retoma o termo **mais distante** (*plataformas de código aberto*). Já **`Tal medida`** realiza **encapsulamento anafórico** (Koch), sintetizando a ação enunciada no período imediatamente anterior: *passar a exigir padrões abertos de interoperabilidade em suas licitações*.
- **A (Incorreta):** Inverte os referentes de *estas* e *aquelas* e erra o núcleo encapsulado por *Tal medida*.
- **B e C (Incorretas):** Atribuem referentes incompatíveis tanto sintática quanto semanticamente com a progressão do texto.""",
    },
    {
        "id": "q-pt-005",
        "discipline": "portugues",
        "module_id": "pt-01",
        "topic": "Operadores Argumentativos e Coesão Sequencial (Koch)",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Analise o período abaixo:

> *"A reformulação da rede interna reduziu as quedas de conexão nos laboratórios e beneficiou **até mesmo** os campi rurais mais afastados; **aliás**, viabilizou a transmissão ao vivo das reuniões do Conselho Superior."*

Conforme os estudos de **Ingedore Villaça Koch** sobre operadores argumentativos, assinale a alternativa CORRETA sobre os efeitos de sentido de **até mesmo** e **aliás** no contexto.""",
        "options": {
            "A": "**Até mesmo** expressa restrição excludente (equivalente a 'apenas'), e **aliás** introduz uma oposição que anula a afirmação anterior.",
            "B": "**Até mesmo** situa 'os campi rurais mais afastados' como o argumento mais forte de uma escala argumentativa favorável à reformulação, e **aliás** acrescenta um argumento adicional que reforça essa avaliação positiva.",
            "C": "**Até mesmo** indica relação de causa e consequência entre laboratórios e campi rurais, enquanto **aliás** expressa condição indispensável para as transmissões.",
            "D": "Ambos os operadores são expletivos de realce e poderiam ser suprimidos sem qualquer alteração na orientação argumentativa ou na força persuasiva do período.",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **B (Correta):** Segundo **Ingedore Koch**, **`até` / `até mesmo`** opera sobre uma **escala argumentativa**, apontando o elemento mais forte/improvável que reforça a tese (se beneficiou até os campi mais afastados, o ganho foi amplo). Já **`aliás`**, nesse contexto, funciona como operador de **acréscimo argumentativo decisivo** (introduzindo outro benefício que soma força à mesma conclusão).
- **A (Incorreta):** *Até mesmo* inclui com ênfase (não exclui como *apenas*), e *aliás* não anula o que foi dito antes.
- **C (Incorreta):** Nenhum dos dois operadores estabelece nexo causal ou condicional.
- **D (Incorreta):** Embora a frase permaneça gramatical sem eles, suprimir operadores argumentativos **altera** diretamente a força persuasiva e o grau de ênfase da argumentação.""",
    },
    {
        "id": "q-pt-006",
        "discipline": "portugues",
        "module_id": "pt-01",
        "topic": "Coerência Textual e Intertextualidade",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": """Considere o seguinte fragmento de uma crônica sobre rotina digital:

> *"Minha tela tem notificações onde canta o algoritmo; as mensagens que aqui gorjeiam não gorjeiam como lá, no tempo em que o silêncio da tarde bastava para pensar."*

Analise as afirmações abaixo à luz das noções de intertextualidade e coerência textual (Koch / Fiorin & Savioli):

**I.** O trecho apresenta **intertextualidade implícita** em forma de paródia/alusão à *Canção do Exílio*, de Gonçalves Dias, exigindo o repertório cultural do leitor para pleno reconhecimento do diálogo textual.
**II.** Um texto só pode ser considerado coerente se apresentar conectivos explícitos em todos os seus períodos, pois coerência e coesão são conceitos idênticos.
**III.** A coerência textual sustenta-se na unidade temática, na progressão de sentido e na ausência de contradições lógicas injustificadas.

Quais estão CORRETAS?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas II.",
            "C": "Apenas II e III.",
            "D": "Apenas I e III.",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

- **I (Correta):** O trecho recria de modo crítico/irônico os versos célebres *"Minha terra tem palmeiras / Onde canta o Sabiá; / As aves, que aqui gorjeiam, / Não gorjeiam como lá"*, sem citar explicitamente o autor ou a obra — caracterizando **intertextualidade implícita** (paródia).
- **II (Incorreta):** **Koch & Travaglia** demonstram que **coesão ≠ coerência**. Há textos plenamente coerentes sem conectivos explícitos na superfície, assim como sequências dotadas de conectivos que resultam incoerentes.
- **III (Correta):** Unidade temática, progressão informacional e não contradição são pilares clássicos da coerência textual.""",
    },
    {
        "id": "q-pt-007",
        "discipline": "portugues",
        "module_id": "pt-01",
        "topic": "Variações Linguísticas",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Observe as duas comunicações produzidas **pelo mesmo Analista de Tecnologia da Informação** no decorrer de um único dia:

1. **Em ofício encaminhado à Reitoria:** *"Encaminho a Vossa Magnificência o relatório técnico referente à indisponibilidade temporária do servidor de autenticação, acompanhado das medidas corretivas já implementadas."*
2. **Em mensagem enviada a um colega de sala:** *"Cara, o servidor de login deu uma caída feia hoje cedo, mas a gente já subiu o patch e normalizou tudo!"*

A diferença linguística verificada entre os dois enunciados exemplifica primordialmente a variação:""",
        "options": {
            "A": "Diafásica (ou situacional/estilística), pois o mesmo falante adequa o grau de formalidade de seu registro ao contexto comunicativo e ao interlocutor.",
            "B": "Diatópica (ou regional), uma vez que reflete exclusivamente diferenças geográficas entre estados brasileiros.",
            "C": "Diacrônica (ou histórica), por resultar da evolução da língua portuguesa ao longo de diferentes séculos.",
            "D": "Diastrática (ou social), visto que os dois textos foram produzidos por indivíduos pertencentes a classes socioeconômicas distintas.",
        },
        "answer": "A",
        "explanation": """**Gabarito: A.**

- **A (Correta):** Quando o **mesmo indivíduo** alterna entre registro formal/culto e registro coloquial conforme a situação, o gênero e o interlocutor, ocorre **variação diafásica (situacional/estilística)**.
- **B (Incorreta):** Variação **diatópica** refere-se a diferenças espaciais/regionais (ex.: *bergamota* vs. *tangerina*).
- **C (Incorreta):** Variação **diacrônica** diz respeito a mudanças históricas no tempo (*Vossa Mercê → você*).
- **D (Incorreta):** O enunciado destaca que ambos os textos foram produzidos pelo **mesmo profissional**; não se trata de confronto entre estratos sociais distintos (**diastrática**).""",
    },

    # =========================================================================
    # MÓDULO PT-02 — FONOLOGIA, ACENTUAÇÃO, HÍFEN, ORTOGRAFIA, LÉXICO, FIGURAS
    # (8 questões: q-pt-008 a q-pt-015)
    # =========================================================================
    {
        "id": "q-pt-008",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Fonologia: Letras, Fonemas e Dígrafos",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """A correta distinção entre letras, fonemas, dígrafos e encontros consonantais é exigência recorrente da gramática normativa (Bechara / Cegalla). Assinale a alternativa cuja análise fonológica está **integralmente CORRETA**.""",
        "options": {
            "A": "Em **'tranquilo'**, há 9 letras e 7 fonemas, pois ocorrem dois dígrafos: o vocálico *an* e o consonantal *qu*.",
            "B": "Em **'guitarra'**, há 8 letras e 7 fonemas, apresentando apenas o dígrafo consonantal *rr*.",
            "C": "Em **'complexo'**, há exatamente 8 letras e 8 fonemas, pois o dígrafo vocálico *om* reduz um fonema enquanto a letra *x* (com som de `/ks/`) representa dois fonemas.",
            "D": "Em **'piscina'**, o grupo *sc* configura encontro consonantal imperfeito, totalizando 7 letras e 7 fonemas.",
        },
        "answer": "C",
        "explanation": """**Gabarito: C.**

- **C (Correta):** A palavra **`complexo`** possui **8 letras** (`c-o-m-p-l-e-x-o`) e **8 fonemas** (`/k/-/õ/-/p/-/l/-/ɛ/-/k/-/s/-/u/`): o dígrafo vocálico **`om`** (`-1` fonema) é compensado exatamente pelo dífono **`x`** = `/ks/` (`+1` fonema).
- **A (Incorreta):** Em **`tranquilo`** (9 letras), o `u` é pronunciado (`/kwi/`), logo **`qu` NÃO é dígrafo**! Há apenas o dígrafo vocálico `an`, resultando em **8 fonemas** (e não 7).
- **B (Incorreta):** Em **`guitarra`** (8 letras), tanto **`gu`** (o `u` não soa) quanto **`rr`** são dígrafos consonantais, resultando em **6 fonemas** (e não 7).
- **D (Incorreta):** Em **`piscina`** (7 letras), **`sc`** representa um único som (`/s/`), sendo **dígrafo consonantal** (e não encontro consonantal), resultando em **6 fonemas**.""",
    },
    {
        "id": "q-pt-009",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Encontros Vocálicos (Ditongo, Tritongo e Hiato)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa em que a classificação do encontro vocálico presente em **todas** as palavras da série está rigorosamente CORRETA segundo a ortoepia e a gramática normativa.""",
        "options": {
            "A": "**gratuito** (hiato) — **saúde** (hiato) — **Paraguai** (tritongo).",
            "B": "**gratuito** (ditongo decrescente oral) — **ruim** (hiato) — **saguão** (tritongo nasal).",
            "C": "**história** (ditongo decrescente) — **enxáguem** (ditongo crescente) — **país** (hiato).",
            "D": "**coordenar** (ditongo crescente) — **herói** (hiato) — **baú** (ditongo decrescente).",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **B (Correta):**
  - **`gratuito`**: divisão correta `gra-tui-to` (paroxítona), com **ditongo decrescente oral** `ui` (a pronúncia *gra-tu-í-to* é inadequada na norma culta);
  - **`ruim`**: divisão `ru-im` (oxítona), com **hiato**;
  - **`saguão`**: divisão `sa-guão`, com **tritongo nasal** (`u` semivogal + `ã` vogal + `o` semivogal).
- **A (Incorreta):** *gratuito* possui ditongo decrescente (`gra-tui-to`), não hiato.
- **C (Incorreta):** *história* tem **ditongo crescente** (`ia`, semivogal + vogal), e *enxáguem* (`en-xá-guem`, `/gwẽj/`) possui **tritongo nasal**.
- **D (Incorreta):** *co-or-de-nar* e *ba-ú* têm **hiato**; *he-rói* tem **ditongo decrescente aberto**.""",
    },
    {
        "id": "q-pt-010",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Acentuação Gráfica — Mesma Regra",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa em que **todas** as palavras são acentuadas graficamente em virtude da **MESMA regra** de acentuação.""",
        "options": {
            "A": "público — relatório — déficit.",
            "B": "país — café — também.",
            "C": "saúde — egoísta — conteúdo.",
            "D": "hífen — fácil — herói.",
        },
        "answer": "C",
        "explanation": """**Gabarito: C.**

- **C (Correta):** Todas as três palavras seguem exatamente a **regra dos hiatos** (`i` ou `u` tônicos como segunda vogal do hiato, formando sílaba sozinhos ou seguidos de `s`): `sa-ú-de`, `e-go-ís-ta`, `con-te-ú-do`.
- **A (Incorreta):** *público* e *déficit* são **proparoxítonas**, mas *relatório* é **paroxítona terminada em ditongo crescente** (`io`).
- **B (Incorreta):** *país* segue a regra do **hiato** (`pa-ís`), enquanto *café* e *também* seguem a regra das **oxítonas** terminadas em `e` e `em`.
- **D (Incorreta):** *hífen* e *fácil* são **paroxítonas** (terminadas em `n` e `l`), enquanto *herói* é **oxítona terminada em ditongo aberto `ói`**.""",
    },
    {
        "id": "q-pt-011",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Novo Acordo Ortográfico — Acentuação e Acentos Diferenciais",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": """À luz do Acordo Ortográfico vigente da Língua Portuguesa, analise as frases a seguir quanto à acentuação gráfica:

**I.** *Os servidores **mantêm** a proposta debatida na **assembleia**, pois a **ideia** evita custos extras.*
**II.** *Eles **leem** os **itens** do edital e **veem** que os **hifens** foram revisados com rigor.*
**III.** *O coordenador não **pode** comparecer ontem, mas hoje **pôde** assinar o termo de posse.*

Está(ão) inteiramente CORRETA(S) quanto à acentuação gráfica:""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas II e III.",
            "C": "I, II e III.",
            "D": "Apenas I e II.",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

- **I (Correta):** **`mantêm`** leva acento circunflexo por concordar com o sujeito plural *os servidores* (diferencial de número); **`assembleia`** e **`ideia`** perderam o acento nos ditongos abertos `ei`/`oi` em paroxítonas no Novo Acordo.
- **II (Correta):** **`leem`** e **`veem`** perderam o acento no hiato `ee`; **`itens`** e **`hifens`** não levam acento porque paroxítonas terminadas em `-ens` não são acentuadas.
- **III (Incorreta):** Os tempos de *poder* foram **invertidos**! O acento diferencial obrigatório **`pôde`** marca o **pretérito perfeito** (*"não **pôde** comparecer ontem"*), enquanto **`pode`** (sem acento) marca o **presente** (*"hoje **pode** assinar"*).""",
    },
    {
        "id": "q-pt-012",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Emprego do Hífen (Novo Acordo Ortográfico)",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa em que **todas** as palavras compostas ou prefixadas estão grafadas CORRETAMENTE segundo o Acordo Ortográfico vigente (VOLP/ABL).""",
        "options": {
            "A": "anti-inflamatório — autoestima — infraestrutura — contrassenha — sub-reitor.",
            "B": "antiinflamatório — auto-estima — infraestrutura — contra-senha — subreitor.",
            "C": "microondas — antirracismo — coordenar — pré-requisito — dia-a-dia.",
            "D": "anti-higiênico — autoescola — semi-analfabeto — bem-vindo — mal humorado.",
        },
        "answer": "A",
        "explanation": """**Gabarito: A.**

- **A (Correta):**
  - **`anti-inflamatório`**: vogais iguais (`i-i`) → usa hífen;
  - **`autoestima`** e **`infraestrutura`**: vogais diferentes (`o+e`, `a+e`) → juntam sem hífen;
  - **`contrassenha`**: prefixo terminado em vogal + `s` → junta e dobra (`ss`);
  - **`sub-reitor`**: prefixo `sub-` antes de `r` → exige hífen.
- **B (Incorreta):** Todos os termos, salvo *infraestrutura*, violam as regras (*anti-inflamatório, autoestima, contrassenha, sub-reitor*).
- **C (Incorreta):** *micro-ondas* exige hífen (vogais iguais `o-o`), e *dia a dia* não leva hífen (composto com elemento de ligação).
- **D (Incorreta):** *semianalfabeto* junta sem hífen (vogais diferentes `i+a`), e *mal-humorado* exige hífen (`mal-` antes de `h`).""",
    },
    {
        "id": "q-pt-013",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Ortografia Oficial (Emprego de Letras)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa que preenche, correta e respectivamente, as lacunas do período abaixo:

> *"Antes que os técnicos ______ para o campus, terão o ______ de ______ o sistema de auditoria sem abrir ______ às normas de segurança."*""",
        "options": {
            "A": "viagem — previlégio — analizar — excessão",
            "B": "viajem — privilégio — analizar — exceção",
            "C": "viagem — privilégio — analisar — excessão",
            "D": "viajem — privilégio — analisar — exceção",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

- **`viajem`** (com **`j`**): forma verbal do presente do subjuntivo de *viajar* (3ª p. plural). Com **`g`** (*viagem*) é apenas o substantivo.
- **`privilégio`** (com **`i`** e **`g`**): nunca *previlégio*; substantivos terminados em `-égio` grafam-se com `g`.
- **`analisar`** (com **`s`**): deriva de *análise* (que já possui `s` no radical → sufixo `-ar`, mantendo o `s`).
- **`exceção`** (com **`xc`** e **`ç`**): correlata a *exceto*; jamais *excessão* (não confundir com *excesso*, de *exceder*).""",
    },
    {
        "id": "q-pt-014",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Emprego dos Porquês e Parônimos/Homônimos",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa que preenche, correta e respectivamente, as lacunas do trecho institucional abaixo:

> *"A comissão divulgou o ______ (1) da alteração: o cronograma precisou ser ______ (2) para corrigir uma data equivocada, ______ (3) o início das provas já estava ______ (4)."*""",
        "options": {
            "A": "por que — ratificado — por que — eminente",
            "B": "porquê — retificado — porque — iminente",
            "C": "porquê — ratificado — porque — iminente",
            "D": "porque — retificado — por quê — eminente",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **(1) `porquê`** (junto e com acento): substantivo antecedido pelo artigo definido **`o`** (= *o motivo*).
- **(2) `retificado`**: o contexto deixa explícito *"para corrigir uma data equivocada"*; **retificar** = corrigir, enquanto **ratificar** = confirmar.
- **(3) `porque`** (junto e sem acento): conjunção causal/explicativa (= *pois / visto que*).
- **(4) `iminente`**: significa *prestes a acontecer, próximo*; já **eminente** significa *ilustre, elevado, notável*.""",
    },
    {
        "id": "q-pt-015",
        "discipline": "portugues",
        "module_id": "pt-02",
        "topic": "Figuras de Linguagem",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Leia o breve trecho literário a seguir:

> *"Naquela sala vazia, **(1) o relógio parecia zombar da nossa pressa**; **(2) li Machado de Assis** para suportar **(3) um silêncio ensurdecedor** enquanto lembrava o velho mestre que **(4) partiu para a eternidade**."*

Nos segmentos numerados de 1 a 4, identificam-se, respectiva e corretamente, as seguintes figuras de linguagem:""",
        "options": {
            "A": "prosopopeia — metonímia — paradoxo — eufemismo.",
            "B": "hipérbole — metáfora — antítese — ironia.",
            "C": "prosopopeia — metáfora — antítese — eufemismo.",
            "D": "metonímia — zeugma — paradoxo — hipérbole.",
        },
        "answer": "A",
        "explanation": """**Gabarito: A.**

- **(1) Prosopopeia (personificação):** atribui ação humana (*zombar*) a um ser inanimado (*o relógio*).
- **(2) Metonímia:** substituição por contiguidade real — emprega-se o nome do **autor pela obra** (*ler Machado de Assis* = ler livros dele). Não é metáfora, pois não há relação de semelhança figurada.
- **(3) Paradoxo (oxímoro):** reúne ideias logicamente contraditórias no **mesmo referente** (*silêncio* + *ensurdecedor*). Na antítese, os opostos apenas se contrapõem sem absurdo lógico na mesma entidade.
- **(4) Eufemismo:** suavização expressiva para a ideia de morte (*partiu para a eternidade*).""",
    },

    # =========================================================================
    # MÓDULO PT-03 — MORFOLOGIA, QUE/SE, VERBOS, FORMAÇÃO DE PALAVRAS, VOZES
    # (7 questões: q-pt-016 a q-pt-022)
    # =========================================================================
    {
        "id": "q-pt-016",
        "discipline": "portugues",
        "module_id": "pt-03",
        "topic": "Classes Gramaticais: Advérbio vs. Adjetivo e Pronomes",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Considerando as regras normativas sobre flexão de advérbios, pronomes e adjetivos (Bechara / Cunha & Cintra), assinale a alternativa **inteiramente CORRETA**.""",
        "options": {
            "A": "A coordenadora ficou meia apreensiva, mas trouxe bastante argumentos para mim apresentar na reunião.",
            "B": "Entre eu e você, todo o candidato deve ler o edital antes de entregar os documentos.",
            "C": "A coordenadora ficou meio apreensiva, mas reuniu bastantes argumentos para eu apresentar na reunião.",
            "D": "Os técnicos estavam bastantes cansados depois de resolverem um problema difícil para eu.",
        },
        "answer": "C",
        "explanation": """**Gabarito: C.**

- **C (Correta):**
  - **`meio`** modifica o adjetivo *apreensiva* → é **advérbio** (= *um pouco*), portanto **invariável**;
  - **`bastantes`** modifica o substantivo plural *argumentos* → é **pronome/adjetivo** (= *muitos*), concordando corretamente no plural;
  - **`para eu apresentar`** → o pronome reto **`eu`** é o sujeito do infinitivo *apresentar*.
- **A (Incorreta):** Flexionou indevidamente o advérbio (*meia apreensiva*), deixou *bastante* no singular diante de substantivo plural (*bastantes argumentos*) e usou *mim* como sujeito de infinitivo (*para mim apresentar*).
- **B (Incorreta):** Após preposição sem verbo no infinitivo, usa-se pronome oblíquo tônico (**Entre mim e você**); além disso, *todo o candidato* significa *o candidato inteiro* (para *qualquer candidato*, usa-se **todo candidato**, sem artigo).
- **D (Incorreta):** *bastante* modifica o adjetivo *cansados* (advérbio invariável → **bastante cansados**), e em final de frase sem verbo sob sua regência usa-se **para mim** (não *para eu*).""",
    },
    {
        "id": "q-pt-017",
        "discipline": "portugues",
        "module_id": "pt-03",
        "topic": "Valores Morfossintáticos do 'QUE'",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Leia o período abaixo, observando as três ocorrências numeradas da palavra **que**:

> *"A auditoria constatou **que** (1) o módulo **que** (2) foi implantado na última sexta-feira apresentava falhas tão sutis **que** (3) passaram despercebidas nos testes iniciais."*

Classificam-se correta e respectivamente as ocorrências (1), (2) e (3) do vocábulo **que** como:""",
        "options": {
            "A": "pronome relativo — conjunção integrante — conjunção causal.",
            "B": "conjunção integrante — pronome relativo — conjunção subordinativa consecutiva.",
            "C": "conjunção integrante — conjunção explicativa — pronome relativo.",
            "D": "partícula expletiva — pronome relativo — conjunção subordinativa comparativa.",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **(1) Conjunção subordinativa integrante:** introduz oração subordinada substantiva objetiva direta; toda a oração pode ser substituída por **ISSO** (*"A auditoria constatou **ISSO**"*).
- **(2) Pronome relativo:** retoma o substantivo antecedente *o módulo* e admite substituição direta por **o qual** (*"o módulo **o qual** foi implantado"*), exercendo a função de sujeito da oração adjetiva.
- **(3) Conjunção subordinativa adverbial consecutiva:** correlacionada ao advérbio intensificador **`tão`** (*"tão sutis **que** passaram despercebidas"*), introduz a consequência da sutileza das falhas.""",
    },
    {
        "id": "q-pt-018",
        "discipline": "portugues",
        "module_id": "pt-03",
        "topic": "Valores Morfossintáticos do 'SE'",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Analise as três ocorrências numeradas da partícula **se** no período a seguir:

> *"Ainda não sabemos **se** (1) o edital será retificado; entretanto, já **se** (2) divulgaram os gabaritos preliminares e confia-**se** (3) na lisura da banca organizadora."*

Os vocábulos destacados (1), (2) e (3) exercem, respectiva e corretamente, as funções de:""",
        "options": {
            "A": "conjunção condicional — índice de indeterminação do sujeito — pronome apassivador.",
            "B": "conjunção integrante — pronome reflexivo — parte integrante do verbo.",
            "C": "conjunção condicional — pronome apassivador — parte integrante do verbo.",
            "D": "conjunção integrante — pronome apassivador — índice de indeterminação do sujeito.",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

- **(1) Conjunção subordinativa integrante:** introduz oração subordinada substantiva objetiva direta (substitua por **ISSO**: *"Ainda não sabemos **ISSO**"*). Não indica hipótese/condição!
- **(2) Pronome apassivador (PA):** ligado ao verbo transitivo direto **`divulgar`** (*quem divulga, divulga algo*); aceita conversão à passiva analítica (*"os gabaritos preliminares já **foram divulgados**"*), razão pela qual o verbo vai ao plural concordando com o sujeito paciente *os gabaritos preliminares*.
- **(3) Índice de indeterminação do sujeito (IIS):** ligado ao verbo transitivo indireto **`confiar em`** (*confia-se em algo*); não admite passiva analítica e mantém o verbo obrigatoriamente na 3ª pessoa do singular.""",
    },
    {
        "id": "q-pt-019",
        "discipline": "portugues",
        "module_id": "pt-03",
        "topic": "Tempos, Modos Verbais e Correlação Verbal",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa em que **todas** as formas verbais estão flexionadas e correlacionadas corretamente de acordo com a norma culta (Bechara / Cegalla).""",
        "options": {
            "A": "Se a banca mantiver o cronograma e o candidato vir a convocação a tempo, os documentos serão entregues no prazo.",
            "B": "Se a banca manter o cronograma e o diretor intervir no processo, os recursos serão julgados amanhã.",
            "C": "Quando o servidor propor o novo fluxograma e ver o parecer técnico, a diretoria aprovaria a mudança.",
            "D": "Caso a equipe revisasse o código antes do envio, o sistema não apresentará instabilidades na estreia.",
        },
        "answer": "A",
        "explanation": """**Gabarito: A.**

- **A (Correta):**
  - **`mantiver`**: futuro do subjuntivo de *manter* (derivado de *ter → tiver*);
  - **`vir`**: futuro do subjuntivo de *ver*;
  - **`serão entregues`**: futuro do presente do indicativo (correlação perfeita com futuro do subjuntivo) + particípio irregular *entregues* com auxiliar *ser* (voz passiva).
- **B (Incorreta):** Erros clássicos no futuro do subjuntivo: *manter* (correto: **mantiver**) e *intervir* (derivado de *vir* → correto: **intervier**).
- **C (Incorreta):** *propor* (correto: **propuser**), *ver* (correto: **vir**), além de quebra de correlação verbal (futuro do subjuntivo pede futuro do presente **aprovará**, e não futuro do pretérito *aprovaria*).
- **D (Incorreta):** Quebra de correlação verbal: pretérito imperfeito do subjuntivo (*revisasse*) exige **futuro do pretérito** (**apresentaria**), e não futuro do presente (*apresentará*).""",
    },
    {
        "id": "q-pt-020",
        "discipline": "portugues",
        "module_id": "pt-03",
        "topic": "Estrutura e Formação de Palavras",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Considerando os processos de formação de palavras descritos por Evanildo Bechara e Domingos Paschoal Cegalla, assinale a alternativa em que **todas** as associações estão CORRETAS.""",
        "options": {
            "A": "**infelizmente** (derivação parassintética) — **passatempo** (composição por aglutinação) — **combate** (derivação regressiva).",
            "B": "**envelhecer** (derivação prefixal e sufixal) — **aguardente** (composição por justaposição) — **o jantar** (derivação imprópria).",
            "C": "**envelhecer** (derivação parassintética) — **infelizmente** (derivação prefixal e sufixal) — **planalto** (composição por aglutinação).",
            "D": "**anoitecer** (derivação regressiva) — **girassol** (composição por aglutinação) — **deslealdade** (derivação parassintética).",
        },
        "answer": "C",
        "explanation": """**Gabarito: C.**

- **C (Correta):**
  - **`envelhecer`**: **derivação parassintética** — prefixo `en-` e sufixo `-ecer` acoplam-se simultaneamente ao radical *velh-* (não existem *envelho* nem *velhecer*);
  - **`infelizmente`**: **derivação prefixal e sufixal** — retirando um afixo, a palavra continua existente (*infeliz* / *felizmente*);
  - **`planalto`**: **composição por aglutinação** (`plano + alto`, com perda fonética do `o`).
- **A (Incorreta):** *infelizmente* é prefixal e sufixal (não parassíntese), e *passatempo* é composição por **justaposição** (sem perda fonética).
- **B (Incorreta):** *envelhecer* é parassintética, e *aguardente* (`água + ardente`) é **aglutinação**.
- **D (Incorreta):** *anoitecer* é parassíntese, *girassol* é justaposição (o duplo `ss` é apenas adaptação ortográfica para preservar o som `/s/`), e *deslealdade* é prefixal e sufixal (*desleal* / *lealdade*).""",
    },
    {
        "id": "q-pt-021",
        "discipline": "portugues",
        "module_id": "pt-03",
        "topic": "Vozes Verbais — Conversão Ativa para Passiva Analítica",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Considere o período na voz ativa:

> *"A equipe de tecnologia **estava revisando** os módulos de autenticação do portal."*

Assinale a alternativa que apresenta a **correta transposição** desse período para a **voz passiva analítica**, preservando rigorosamente o tempo, o modo e o aspecto verbais originais.""",
        "options": {
            "A": "Os módulos de autenticação do portal foram revisados pela equipe de tecnologia.",
            "B": "Os módulos de autenticação do portal estavam sendo revisados pela equipe de tecnologia.",
            "C": "Os módulos de autenticação do portal eram revisados pela equipe de tecnologia.",
            "D": "Os módulos de autenticação do portal tinham sido revisados pela equipe de tecnologia.",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **B (Correta):** Na conversão para a voz passiva analítica, o objeto direto (*os módulos de autenticação do portal*) torna-se sujeito paciente; o sujeito agente (*a equipe de tecnologia*) torna-se agente da passiva (*pela equipe de tecnologia*); e a locução verbal de 2 verbos no pretérito imperfeito contínuo (**`estava revisando`**) ganha o auxiliar **`ser`** no gerúndio (`estavam` concordando no plural + `sendo` + particípio `revisados`) → **`estavam sendo revisados`** (regra do `+1` verbo!).
- **A (Incorreta):** Corresponde ao pretérito perfeito (*"revisou"*).
- **C (Incorreta):** Corresponde ao pretérito imperfeito simples (*"revisava"*), perdendo o aspecto contínuo da locução.
- **D (Incorreta):** Corresponde ao pretérito mais-que-perfeito composto (*"tinha revisado"*).""",
    },
    {
        "id": "q-pt-022",
        "discipline": "portugues",
        "module_id": "pt-03",
        "topic": "Vozes Verbais — Passiva Sintética, Analítica e Restrições",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": """Analise as afirmações a seguir sobre as vozes verbais na Língua Portuguesa (Bechara / Cegalla):

**I.** A frase *"Analisaram-se os recursos interpostos dentro do prazo"* está na voz passiva sintética e equivale, na voz passiva analítica, a *"Os recursos interpostos dentro do prazo foram analisados"*.
**II.** A frase *"Necessita-se de novos servidores nos laboratórios"* admite conversão regular para a voz passiva analítica (*"Novos servidores são necessitados nos laboratórios"*).
**III.** Em *"O edital de retificação foi assinado pela reitora"*, a expressão *"pela reitora"* exerce a função sintática de agente da passiva.

Quais afirmações estão CORRETAS?""",
        "options": {
            "A": "Apenas I e III.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "A",
        "explanation": """**Gabarito: A.**

- **I (Correta):** O verbo **`analisar`** é transitivo direto (VTD); acompanhado de `se` (pronome apassivador), forma voz passiva sintética perfeitamente convertível em *"Os recursos interpostos dentro do prazo foram analisados"*.
- **II (Incorreta):** **`Necessitar de`** é verbo transitivo indireto (VTI). Verbos transitivos indiretos **não** admitem conversão para a voz passiva; o `se` em *"Necessita-se de novos servidores"* é **índice de indeterminação do sujeito** (voz ativa com sujeito indeterminado).
- **III (Correta):** Na voz passiva analítica, o termo preposicionado que indica quem praticou a ação sofrida pelo sujeito paciente (*pela reitora*) é o **agente da passiva**.""",
    },

    # =========================================================================
    # MÓDULO PT-04 — SINTAXE, CONJUNÇÕES, RELATIVOS, REGÊNCIA, CRASE,
    # CONCORDÂNCIA, COLOCAÇÃO PRONOMINAL E PONTUAÇÃO
    # (8 questões: q-pt-023 a q-pt-030)
    # =========================================================================
    {
        "id": "q-pt-023",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Funções Sintáticas: Complemento Nominal vs. Adjunto Adnominal",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Considere o período abaixo e os três termos destacados:

> *"A aprovação **do projeto** (1) pelo conselho dependia da avaliação **dos técnicos** (2) e mostrou-se indispensável **à comunidade** (3)."*

As expressões destacadas (1), (2) e (3) exercem, respectiva e corretamente, as funções sintáticas de:""",
        "options": {
            "A": "adjunto adnominal — adjunto adnominal — objeto indireto.",
            "B": "complemento nominal — complemento nominal — adjunto adnominal.",
            "C": "adjunto adnominal — complemento nominal — complemento nominal.",
            "D": "complemento nominal — adjunto adnominal — complemento nominal.",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

Aplicando os 3 critérios clássicos de **Bechara** e **Cegalla**:
- **(1) `do projeto` — Complemento Nominal:** liga-se ao substantivo abstrato *aprovação* com **sentido paciente/alvo** (o projeto **é aprovado**, sofre a ação).
- **(2) `dos técnicos` — Adjunto Adnominal:** liga-se ao substantivo abstrato *avaliação* com **sentido agente** (os técnicos **avaliam**, praticam a ação).
- **(3) `à comunidade` — Complemento Nominal:** liga-se ao **adjetivo** *indispensável* — todo termo preposicionado que completa sentido de adjetivo ou advérbio é **sempre complemento nominal** (nunca adjunto adnominal nem objeto indireto, pois este completa verbo!).""",
    },
    {
        "id": "q-pt-024",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Conjunções/Nexos e Substituição Equivalente",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC — Texto curto",
        "stem": """Leia o breve texto a seguir:

> A consolidação de serviços públicos digitais requer planejamento plurianual e governança de dados. **Conquanto** o orçamento anual tenha sofrido restrições expressivas, o instituto manteve os investimentos em pesquisa aplicada, **porquanto** a inovação tecnológica constitui eixo estratégico do seu Plano de Desenvolvimento Institucional.

Assinale a alternativa que substitui os conectivos **Conquanto** e **porquanto**, respectivamente, preservando **tanto o sentido original quanto a correção gramatical** do período.""",
        "options": {
            "A": "Contanto que — portanto.",
            "B": "Mas — embora.",
            "C": "Embora — visto que.",
            "D": "Portanto — à medida que.",
        },
        "answer": "C",
        "explanation": """**Gabarito: C.**

- **C (Correta):** **`Conquanto`** é conjunção subordinativa **concessiva** (equivalente exato a **`Embora`**, *ainda que*, *mesmo que*), mantendo perfeita compatibilidade com o verbo no subjuntivo (*tenha sofrido*). **`Porquanto`** é conjunção **causal/explicativa** (equivalente a **`visto que`**, *já que*, *porque*).
- **A (Incorreta):** Pegadinha clássica de paronímia de nexos! *Contanto que* é **condicional** (= *desde que*), e *portanto* é **conclusiva**.
- **B (Incorreta):** *Mas* é coordenativa adversativa (não inicia oração subordinada anteposta com subjuntivo), e *embora* é concessiva (não causal).
- **D (Incorreta):** *Portanto* é conclusiva e *à medida que* expressa proporção (ambas destroem o sentido original).""",
    },
    {
        "id": "q-pt-025",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Pronomes Relativos (cujo, onde, aonde, em que)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa em que o emprego dos **pronomes relativos** respeita integralmente a norma culta da Língua Portuguesa (Bechara / Cegalla).""",
        "options": {
            "A": "O edital cujas as normas foram publicadas define a etapa onde os candidatos apresentarão seus títulos.",
            "B": "O edital cujas normas foram atualizadas define os campi aonde os candidatos deverão dirigir-se e a etapa em que serão avaliados.",
            "C": "A comissão, cujo o parecer foi unânime, indicou os locais onde os fiscais deverão encaminhar-se.",
            "D": "A legislação onde nos baseamos estabelece critérios cujos os efeitos vigoram imediatamente.",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **B (Correta):**
  - **`cujas normas`**: indica posse (*normas do edital*), concorda com o termo seguinte e **não** admite artigo após si;
  - **`campi aonde ... dirigir-se`**: retoma lugar físico combinado com verbo de movimento que rege a preposição `a` (*dirigir-se a*) → **`aonde`**;
  - **`etapa em que`**: como *etapa* não é lugar físico, substitui-se corretamente o uso indevido de *onde* por **`em que`**.
- **A (Incorreta):** Dois erros clássicos: artigo proibido após *cujas* (**cujas as**) e uso de *onde* para referente não locativo (**etapa onde**).
- **C (Incorreta):** Artigo proibido (**cujo o**) e falta da preposição `a` regida por *encaminhar-se* (**locais aonde**).
- **D (Incorreta):** *Onde* não retoma *legislação* (correto: **em que / na qual**), além do erro **cujos os**.""",
    },
    {
        "id": "q-pt-026",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Regência Verbal e Nominal (Celso Pedro Luft)",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """De acordo com a norma culta e a regência verbal sistematizada por **Celso Pedro Luft**, assinale a alternativa **inteiramente CORRETA**.""",
        "options": {
            "A": "O analista assistiu o debate ontem e preferiu mais a ferramenta aberta do que a proprietária.",
            "B": "Todos simpatizaram-se com o novo sistema, embora alguns tenham esquecido do prazo de entrega.",
            "C": "A alteração do cronograma implicará em custos adicionais aos setores que não obedeceram o regulamento.",
            "D": "O analista assistiu ao debate, visou ao aprimoramento do sistema e preferiu a solução aberta à proprietária, pois a mudança implicava redução de custos.",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

- **D (Correta):**
  - **`assistiu ao debate`**: no sentido de *presenciar/ver*, *assistir* é VTI com preposição `a`;
  - **`visou ao aprimoramento`**: no sentido de *objetivar/almejar*, *visar* é VTI com preposição `a`;
  - **`preferiu a solução aberta à proprietária`**: *preferir algo a algo* (sem *mais* e sem *do que*; crase em `à` = prep. `a` + art. `a` antes de *solução* subentendido);
  - **`implicava redução`**: no sentido de *acarretar*, *implicar* é VTD na norma culta rigorosa (sem preposição *em*).
- **A (Incorreta):** *Assistir* (= presenciar) pede preposição `a` (*assistiu ao debate*), e *preferir* repele *mais* e *do que*.
- **B (Incorreta):** *Simpatizar* **não** é verbo pronominal (correto: **simpatizaram com**), e *esquecer* sem pronome é VTD (**esquecido o prazo** ou **se esquecido do prazo**).
- **C (Incorreta):** *Implicar* (= acarretar) dispensa *em* (**implicará custos**), e *obedecer* é sempre VTI com `a` (**obedeceram ao regulamento**).""",
    },
    {
        "id": "q-pt-027",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Emprego do Acento Indicativo de Crase",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa que preenche, correta e respectivamente, as lacunas do comunicado abaixo quanto ao emprego do acento indicativo de crase:

> *"O módulo de inscrições estará disponível ______ (1) partir de segunda-feira, com suporte técnico das 8h ______ (2) 18h, permitindo acesso imediato ______ (3) qualquer servidor interessado em encaminhar solicitações ______ (4) Pró-Reitoria de Ensino."*""",
        "options": {
            "A": "a — às — a — à",
            "B": "à — as — a — à",
            "C": "a — às — à — a",
            "D": "à — às — a — a",
        },
        "answer": "A",
        "explanation": """**Gabarito: A.**

- **(1) `a` (sem crase):** Proibida antes de **verbo** (*partir*).
- **(2) `às` (com crase):** Obrigatória antes de **hora determinada** em paralelismo com *das* (*das 8h às 18h*).
- **(3) `a` (sem crase):** Proibida antes de **pronome indefinido** (*qualquer*), que não admite artigo feminino.
- **(4) `à` (com crase):** Obrigatória pela fusão da preposição `a` (exigida por *encaminhar algo a alguém/órgão*) com o artigo definido feminino `a` que determina *Pró-Reitoria de Ensino* (teste do masculino: *encaminhar solicitações **ao** Conselho de Ensino*).""",
    },
    {
        "id": "q-pt-028",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Concordância Verbal e Nominal",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Assinale a alternativa que observa integralmente as regras de **concordância verbal e nominal** da gramática normativa.""",
        "options": {
            "A": "Devem haver novos editais neste semestre, e seguem em anexas as planilhas revisadas pela diretoria.",
            "B": "Fazem dois anos que existem vagas abertas, mas ainda é proibido a permanência de visitantes sem crachá.",
            "C": "Deve haver novos editais neste semestre, e seguem anexas as planilhas com menos exigências burocráticas, pois é proibida a inscrição fora do prazo.",
            "D": "Houveram dúvidas durante a audiência porque havia menas vagas disponíveis, e os fiscais permaneceram alertas.",
        },
        "answer": "C",
        "explanation": """**Gabarito: C.**

- **C (Correta):**
  - **`Deve haver novos editais`**: *haver* no sentido de *existir* é impessoal e transmite a 3ª pessoa do singular ao auxiliar *dever*;
  - **`seguem anexas as planilhas`**: o adjetivo *anexo* concorda em gênero e número com *as planilhas*;
  - **`menos exigências`**: *menos* é palavra invariável;
  - **`é proibida a inscrição`**: como o sujeito *a inscrição* vem precedido de artigo feminino, a expressão *é proibida* flexiona-se normalmente.
- **A (Incorreta):** Pluralizou *haver* impessoal (**Deve haver**) e flexionou a locução invariável *em anexo* (**em anexo** ou **anexas**).
- **B (Incorreta):** *Fazer* indicando tempo decorrido é impessoal (**Faz dois anos**), e *é proibido* deve concordar com o determinante feminino `a` (**é proibida a permanência**).
- **D (Incorreta):** *Haver* impessoal não vai ao plural (**Houve dúvidas**), não existe *menas* (**menos vagas**), e o advérbio *alerta* é invariável (**permaneceram alerta**).""",
    },
    {
        "id": "q-pt-029",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Colocação Pronominal (Próclise, Mesóclise e Ênclise)",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": """Segundo as regras de colocação pronominal sistematizadas por **Bechara** e **Cegalla**, assinale a alternativa **inteiramente CORRETA**.""",
        "options": {
            "A": "Se adota atualmente o protocolo digital, e realizará-se a auditoria assim que enviarem-nos os relatórios.",
            "B": "Atualmente, adota-se o protocolo digital, e realizar-se-á a auditoria assim que nos enviarem os dados que não se encontram disponíveis.",
            "C": "Atualmente, se adota o protocolo digital, e a comissão havia comunicado-nos que não se alterará a data.",
            "D": "Não realiza-se a prova sem identificação oficial, mas o sistema já tinha informado-lhe o local de acesso.",
        },
        "answer": "B",
        "explanation": """**Gabarito: B.**

- **B (Correta):** Todas as quatro colocações atendem com precisão à gramática normativa:
  1. **`Atualmente, adota-se`**: a vírgula após o advérbio anula o poder atrativo da próclise, exigindo **ênclise**;
  2. **`e realizar-se-á`**: verbo no futuro do presente sem fator obrigatório de próclise → **mesóclise**;
  3. **`assim que nos enviarem`**: locução conjuntiva subordinativa (*assim que*) atrai **próclise**;
  4. **`que não se encontram`**: pronome relativo (`que`) + advérbio de negação (`não`) exigem **próclise**.
- **A (Incorreta):** Praticou próclise em início absoluto de frase (*Se adota*), ênclise em verbo no futuro (*realizará-se* — proibido!) e ênclise após conjunção subordinativa (*assim que enviarem-nos*).
- **C (Incorreta):** Próclise logo após vírgula (*Atualmente, se adota*) e ênclise proibida após particípio (*havia comunicado-nos* → correto: *havia-nos comunicado* ou *havia nos comunicado*).
- **D (Incorreta):** Ignorou o fator negativo de próclise (*Não se realiza*) e usou ênclise proibida após particípio (*tinha informado-lhe*).""",
    },
    {
        "id": "q-pt-030",
        "discipline": "portugues",
        "module_id": "pt-04",
        "topic": "Pontuação: Vírgula, Travessão e Alteração de Sentido",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC — Texto curto",
        "stem": """Leia o período abaixo com atenção à pontuação empregada:

> *"Os servidores do campus, que participaram da capacitação, concluíram a migração do banco de dados, uma etapa crítica do cronograma, antes do prazo previsto."*

Sobre a pontuação e os sentidos construídos nesse período, assinale a alternativa CORRETA.""",
        "options": {
            "A": "A supressão apenas da primeira vírgula (logo após 'campus') manteria a correção gramatical, tornando o período mais direto.",
            "B": "O trecho 'uma etapa crítica do cronograma' desempenha função de vocativo e, por isso, não poderia ser isolado por travessões.",
            "C": "A inserção de uma vírgula imediatamente após o verbo 'concluíram' seria facultativa para conferir ênfase ao objeto direto.",
            "D": "A retirada das duas vírgulas que isolam 'que participaram da capacitação' preserva a correção gramatical, mas altera o sentido original, transformando a oração adjetiva explicativa em restritiva.",
        },
        "answer": "D",
        "explanation": """**Gabarito: D.**

- **D (Correta):** Entre vírgulas, *'que participaram da capacitação'* é **oração subordinada adjetiva explicativa** (pressupõe que **todos** os servidores do campus participaram). Retirando-se **ambas** as vírgulas, a frase continua gramaticalmente correta, mas passa a **adjetiva restritiva**, restringindo o sujeito apenas à parcela dos servidores que participou — o que **altera substancialmente o sentido**!
- **A (Incorreta):** Retirar apenas uma vírgula de uma oração intercalada deixa o sujeito (*Os servidores do campus...*) separado do verbo (*concluíram*) por vírgula única, erro sintático grave.
- **B (Incorreta):** *'uma etapa crítica do cronograma'* é **aposto explicativo** (e não vocativo), podendo perfeitamente ser isolado por **duplo travessão** ou parênteses.
- **C (Incorreta):** É proibido separar o verbo (*concluíram*) de seu complemento direto (*a migração do banco de dados*) por vírgula.""",
    },
]
