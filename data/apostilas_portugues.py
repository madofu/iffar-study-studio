"""
Apostilas de Língua Portuguesa — Concurso IFFar Edital nº 406/2026 (Banca FUNDATEC).

Conteúdo estruturado segundo o esquema de `data/schema.py` e rigorosamente alinhado
à bibliografia de referência cobrada pela FUNDATEC:
- Evanildo Bechara (Moderna Gramática Portuguesa)
- Domingos Paschoal Cegalla (Novíssima Gramática da Língua Portuguesa)
- Celso Cunha & Lindley Cintra (Nova Gramática do Português Contemporâneo)
- Celso Pedro Luft (Dicionário Prático de Regência Verbal e Nominal; ABC da Língua Culta)
- Ingedore Villaça Koch (A Coesão Textual; Desvendando os Segredos do Texto)
- Luiz Antônio Marcuschi (Produção Textual, Análise de Gêneros e Compreensão)
- José Luiz Fiorin & Francisco Platão Savioli (Para Entender o Texto; Lições de Texto)
"""

from __future__ import annotations

from typing import Dict, List

APOSTILAS_PORTUGUES: List[Dict] = [
    # =========================================================================
    # MÓDULO PT-01
    # =========================================================================
    {
        "id": "pt-01",
        "discipline": "portugues",
        "discipline_label": "Língua Portuguesa",
        "order": 1,
        "title": "Interpretação Textual, Argumentação, Gêneros/Tipos Textuais e Coesão/Coerência",
        "subtitle": "Leitura estratégica padrão FUNDATEC: implícitos (Fiorin/Savioli), gêneros e tipos (Marcuschi), coesão e coerência (Koch) e variações linguísticas.",
        "priority": "Alta",
        "estimated_minutes": 55,
        "edital_items": [
            "Compreensão e interpretação de textos verbais e não verbais; fato e opinião",
            "Intencionalidade discursiva, ideias principais e secundárias, intertextualidade",
            "Pressupostos e subentendidos (Fiorin & Savioli)",
            "Tipologia textual (narração, descrição, dissertação/argumentação, exposição, injunção) e gêneros textuais (Marcuschi)",
            "Coesão referencial e sequencial (Ingedore Villaça Koch), coerência textual e variações linguísticas",
        ],
        "sections": [
            {
                "id": "pt01-s1",
                "heading": "1. Compreensão vs. Interpretação, Fato vs. Opinião e Estrutura Argumentativa",
                "body_md": """Na prova da **FUNDATEC**, quase metade dos acertos em Língua Portuguesa nasce de distinguir o que está **dito na superfície do texto** do que pode ser **legitimamente inferido**, sem cair em extrapolações.

### Compreensão x Interpretação x Erros Clássicos

| Tipo de Comando na Prova | O que a banca exige | Expressões típicas no enunciado |
|---|---|---|
| **Compreensão (explícito)** | Localizar ou parafrasear informação expressa no texto | *"Segundo o texto..."*, *"O autor afirma que..."*, *"De acordo com o 2º parágrafo..."* |
| **Interpretação (implícito legítimo)** | Deduzir conclusão logicamente autorizada pelas pistas textuais | *"Infere-se que..."*, *"Depreende-se..."*, *"O texto permite concluir..."* |
| **Extrapolação (ERRO)** | Afirmação que até pode ser verdadeira no mundo real, mas ultrapassa o texto | Generalizações (*sempre, nunca, todos, unicamente*) ausentes no texto |
| **Redução (ERRO)** | Toma a parte pelo todo ou restringe indevidamente a tese | Recorta um exemplo secundário como se fosse a ideia central |
| **Contradição (ERRO)** | Inverte causa e consequência ou nega ponto defendido pelo autor | Troca *"embora X, Y"* por *"porque X, Y"* |

### Fato vs. Opinião e Intencionalidade Discursiva

- **Fato:** enunciado objetivo, verificável e constatável por dados, datas, estatísticas ou eventos (*"Em 2025, 78% dos requerimentos acadêmicos foram protocolados em meio digital."*).
- **Opinião:** juízo de valor, avaliação subjetiva ou posicionamento do enunciador. Fique atento aos **modalizadores avaliativos** (*infelizmente, lamentavelmente, imprescindível, absurdo, avanço notável, deveria*).
- **Ideia Principal vs. Ideias Secundárias:** a ideia principal (**tópico frasal / tese**) condensa o propósito central do texto ou parágrafo; as ideias secundárias dão suporte por meio de exemplos, citações de autoridade, dados estatísticos, comparações ou detalhamentos.
- **Intencionalidade discursiva:** todo texto persegue uma finalidade comunicativa predominante — informar, convencer/persuadir, instruir, relatar, emocionar ou criticar (por exemplo, por meio de ironia).""",
                "fundatec_trap": "A FUNDATEC costuma colocar nas alternativas uma frase **verdadeira no senso comum** (extrapolação) ou com **palavras restritivas** (*apenas, exclusivamente, sempre*) que não constam no texto. Valide cada alternativa voltando à linha exata: se você precisou 'imaginar demais' para justificá-la, elimine-a.",
            },
            {
                "id": "pt01-s2",
                "heading": "2. Pressupostos, Subentendidos e Intertextualidade (Fiorin & Savioli / Koch)",
                "body_md": """Segundo **Fiorin & Savioli** (*Para Entender o Texto*), a leitura madura alcança os **sentidos implícitos**, divididos em duas categorias rigorosas:

### Pressupostos vs. Subentendidos

| Critério | Pressuposto | Subentendido |
|---|---|---|
| **Ancoragem linguística** | Possui **marca gramatical/lexical explícita** na frase | **Não** possui marca linguística fixa; nasce do contexto situacional |
| **Responsabilidade** | Do **enunciador** (não pode negá-lo sem se contradizer) | Do **leitor/ouvinte** (o falante pode recuar: *"Eu não disse isso!"*) |
| **Teste da negação** | Permanece verdadeiro mesmo quando se nega a oração principal | Desaparece ou muda conforme a situação pragmática |
| **Exemplo prático** | *"O servidor **deixou de** chegar atrasado."* → Pressuposto: antes ele chegava atrasado. | *"Que sala abafada hoje..."* → Subentendido: *"Por favor, abra a janela ou ligue o ar."* |

### Principais Gatilhos de Pressuposto (memorize!)
1. **Advérbios e locuções:** *ainda, já, novamente, outra vez, até mesmo, apenas, finalmente* (*"Ele **ainda** mora em Santa Maria"* → já morava antes).
2. **Verbos de mudança ou permanência de estado:** *deixar de, passar a, continuar, tornar-se, permanecer, começar a* (*"O edital **passou a** exigir certificação"* → antes não exigia).
3. **Adjetivos e orações adjetivas explicativas:** *"Os sistemas obsoletos, que geravam falhas diárias, foram substituídos."*
4. **Conjunções e orações subordinadas:** *"Embora chovesse, fomos ao campus"* → pressupõe que a chuva costuma dificultar a ida.

### Intertextualidade (Ingedore Villaça Koch)
É o diálogo entre um texto e outros textos anteriores:
- **Intertextualidade explícita:** a fonte é citada diretamente (citação com aspas, referência bibliográfica, menção expressa à lei ou ao autor).
- **Intertextualidade implícita:** ocorre sem citação expressa, exigindo repertório do leitor para recuperar o texto-fonte. Manifesta-se em:
  - **Paráfrase:** retomada que **mantém** o sentido/posicionamento do texto original com novas palavras.
  - **Paródia:** retomada que **subverte, ironiza ou critica** o texto original (ex.: parodiar *Canção do Exílio*).
  - **Alusão:** referência indireta a um fato histórico, mito, obra ou provérbio (*"Era o seu calcanhar de Aquiles"*).""",
                "fundatec_trap": "Não chame de **subentendido** aquilo que tem gatilho lexical claro (*ainda, já, deixou de, voltou a*). Se a informação está amarrada a uma palavra específica da frase e resiste ao teste da negação (*'Ele não deixou de estudar'* ainda pressupõe que estudava antes), trata-se de **pressuposto**.",
            },
            {
                "id": "pt01-s3",
                "heading": "3. Tipologia Textual vs. Gêneros Textuais (Luiz Antônio Marcuschi)",
                "body_md": """A distinção proposta por **Luiz Antônio Marcuschi** é referência absoluta em concursos de nível superior da FUNDATEC.

- **Tipo Textual (Sequência Textual):** construto teórico definido pela natureza linguística da composição (aspectos lexicais, sintáticos, tempos verbais e relações lógicas). Forma um conjunto **limitado** (cerca de 5 tipos).
- **Gênero Textual:** texto empiricamente realizado que cumpre função sociocomunicativa concreta na vida cotidiana, histórica e institucional. Forma um conjunto **aberto e praticamente infinito** (notícia, crônica, editorial, ofício, memorando, edital, artigo científico, e-mail, bula, receita, resumo, piada, relatório técnico).

> **Heterogeneidade tipológica (Marcuschi):** um mesmo gênero textual costuma combinar vários tipos textuais (ex.: uma carta pessoal pode narrar fatos, descrever lugares e argumentar). Classifica-se o texto pelo **tipo predominante**.

### Quadro Comparativo dos 5 Tipos Textuais

| Tipo Textual | Propósito Central | Marcas Linguísticas Típicas | Gêneros onde predomina |
|---|---|---|---|
| **Narração** | Relatar ações/fatos situados no tempo e espaço (enredo, personagens, clímax) | Verbos de ação no pretérito perfeito/imperfeito, marcadores temporais (*então, depois, quando*) | Conto, crônica narrativa, romance, notícia, relato pessoal |
| **Descrição** | Retratar características físicas, psicológicas ou espaciais (efeito fotográfico) | Verbos de estado/ligação (*ser, estar, parecer*) no presente ou pret. imperfeito, adjetivos, locuções adjetivas | Retrato, laudo descritivo, anúncio classificado, perfil técnico |
| **Dissertação Argumentativa** | Defender tese/ponto de vista buscando persuadir o leitor | Presente atemporal, operadores argumentativos (*portanto, embora, contudo*), modalizadores, argumentos | Artigo de opinião, editorial, ensaio, parecer jurídico, redação dissertativa |
| **Exposição (Dissertação Expositiva)** | Explicar, conceituar ou informar com objetividade, sem foco persuasivo central | Presente do indicativo, definições, comparações, linguagem referencial e clara | Verbete de enciclopédia, livro didático, seminário, resumo, relatório informativo |
| **Injunção (Instrucional)** | Orientar, instruir, recomendar, ordenar ou regulamentar condutas | Verbos no **imperativo**, infinitivo impessoal ou futuro do presente com valor de norma | Receita culinária, manual de usuário, bula, edital, regulamento, tutorial |""",
                "fundatec_trap": "A FUNDATEC adora trocar **gênero** por **tipo** nas alternativas (ex.: chamar *crônica* ou *artigo de opinião* de 'tipo textual', ou chamar *narração* de 'gênero textual'). Também cuidado para não classificar um texto expositivo como argumentativo só porque ele cita opiniões de terceiros sem assumir tese própria.",
            },
            {
                "id": "pt01-s4",
                "heading": "4. Coesão Textual: Referencial e Sequencial (Ingedore Villaça Koch)",
                "body_md": """Para **Ingedore Villaça Koch** (*A Coesão Textual*), a coesão é o conjunto de mecanismos linguísticos que estabelecem ligação formal entre palavras, períodos e parágrafos. Divide-se em dois grandes eixos:

### A. Coesão Referencial (retomada ou antecipação de referentes)
1. **Anáfora:** retoma um termo já mencionado anteriormente (*"O edital foi publicado; **ele** traz 10 vagas."*).
2. **Catáfora:** antecipa um termo que será explicitado adiante (*"Só desejamos **isto**: transparência nos processos."*).
3. **Elipse:** omissão de um termo facilmente recuperável pelo contexto (*"A comissão analisou os títulos e [a comissão] homologou o resultado."*).
4. **Substituição lexical e encapsulamento anafórico:** uso de sinônimos, hiperônimos (*Python → essa linguagem*) ou rótulos que condensam toda uma ideia anterior (*"Os servidores passaram a adotar assinaturas digitais. **Tal medida** reduziu custos."*).

#### Emprego Textual dos Pronomes Demonstrativos (*este / esse / aquele*)
| Pronome | Função Textual (Anáfora / Catáfora) | Referência entre dois elementos já citados |
|---|---|---|
| **Este / esta / isto** | **Catáfora** (anuncia o que vem depois) | Retoma o termo **mais próximo** (o último citado) |
| **Esse / essa / isso** | **Anáfora** (retoma o que já foi dito) | Retoma ideia/segmento anterior em sentido amplo |
| **Aquele / aquela / aquilo** | Retoma referente distante no tempo/texto | Retoma o termo **mais distante** (o primeiro citado) |

*Exemplo:* *"Analisamos **Django** e **FastAPI**: **este** destaca-se pela tipagem assíncrona nativa; **aquele**, pelo ecossistema administrativo completo."* (`este` = FastAPI; `aquele` = Django).

### B. Coesão Sequencial e Operadores Argumentativos (Koch)
Garante a progressão do texto encadeando ideias por meio de conectivos e **operadores argumentativos** — elementos que orientam a força persuasiva dos enunciados:
- **Soma / reforço argumentativo:** *além disso, ademais, não só... mas também, inclusive, até mesmo* (aponta o argumento mais forte da escala!).
- **Contraposição / quebra de expectativa:** *mas, porém, contudo, entretanto, embora, ainda que* (em `X, mas Y`, prevalece a orientação argumentativa de **Y**; em `Embora X, Y`, também prevalece **Y**!).
- **Acréscimo decisivo ou retificação:** *aliás* (introduz argumento adicional que reforça ou corrige sutilmente o que foi dito).
- **Limite mínimo na escala:** *pelo menos, ao menos, no mínimo*.
- **Conclusão / explicação / causa:** *portanto, logo, por conseguinte, pois, visto que, já que*.""",
                "fundatec_trap": "Nas questões de referenciação (*'O pronome **o / lhe / ele / isso / esta** na linha X retoma...'*), **nunca** marque automaticamente o substantivo mais próximo. Leia a oração substituindo o pronome pelo candidato a referente e confira concordância de gênero, número e sentido lógico no contexto.",
            },
            {
                "id": "pt01-s5",
                "heading": "5. Coerência Textual e Variações Linguísticas",
                "body_md": """### Coerência Textual (Plano Semântico-Pragmático)
Enquanto a coesão atua na superfície linguística, a **coerência** é a possibilidade de construir sentido unitário para o texto (Koch & Travaglia). Seus pilares são:
- **Não contradição:** as afirmações internas não podem se anular logicamente (salvo recurso deliberado como paradoxo/ironia).
- **Unidade temática e relevância:** os parágrafos convergem para um eixo central.
- **Progressão temática:** cada segmento acrescenta informação nova sobre o tema já dado (evita circularidade estéril).
- **Adequação pragmática e conhecimento partilhado:** compatibilidade com o gênero, o interlocutor e o mundo referido.

> **Atenção:** Um texto pode ser **coerente sem coesão explícita** (ex.: poemas ou listas telegráficas ligadas pelo sentido) e pode ser **coeso na superfície, porém incoerente** (*"Estudei muito, portanto não aprendi nada porque a mesa é azul"*).

### Variações Linguísticas (Cunha & Cintra / Marcuschi)
A língua portuguesa é viva e heterogênea. A gramática normativa padroniza a **norma culta/padrão** para contextos formais e institucionais, mas reconhece que a língua varia em cinco eixos:

| Dimensão | Fator de Variação | Exemplos Clássicos |
|---|---|---|
| **Diatópica** (geográfica/regional) | Região, estado ou país | *bergamota / mexerica / tangerina*; *aipim / mandioca / macaxeira*; *tu vais* (RS) vs. *você vai* |
| **Diastrática** (social) | Grupo social, escolaridade, profissão, faixa etária | Jargões técnicos (*implantação (deploy), acórdão*), gírias juvenis, variedades populares vs. escolarizadas |
| **Diafásica** (situacional/estilística) | Contexto comunicativo e grau de formalidade | O **mesmo falante** redige um ofício formal no trabalho e usa linguagem coloquial num grupo de amigos |
| **Diacrônica** (histórica/temporal) | Época histórica | *Vossa Mercê → vosmecê → você*; *pharmácia → farmácia*; arcaísmos (*asinha, outrossim*) |
| **Diamésica** (meio/modalidade) | Canal utilizado (fala vs. escrita) | Hesitações e marcadores da oralidade (*né, aí, tipo*) vs. planejamento sintático da escrita |

- **Adequação linguística:** escolher o registro apropriado à situação (um ofício exige variedade padrão formal; uma crônica pode explorar coloquialismo ou regionalismo como recurso expressivo).""",
                "fundatec_trap": "A banca frequentemente descreve o **mesmo falante** mudando da linguagem formal para a informal conforme o ambiente e oferece *variação diastrática* como isca. Lembre-se: mudança de registro conforme a **situação** é **diafásica**; mudança ligada à camada social/grupo profissional é **diastrática**.",
            },
        ],
        "quick_review": [
            "Compreensão = dado explícito na superfície; Interpretação = inferência logicamente autorizada; Extrapolação = fora do texto (mesmo sendo verdade no mundo real).",
            "Pressuposto tem gatilho linguístico explícito (ainda, já, deixou de, novamente) e sobrevive à negação; Subentendido é insinuação contextual sob responsabilidade do leitor.",
            "Marcuschi: Tipos textuais são limitados (~5: narração, descrição, dissertação argumentativa, exposição, injunção); Gêneros textuais são infinitos (notícia, ofício, crônica, edital).",
            "Em 'A e B: este... aquele...', ESTE retoma o último citado (B) e AQUELE retoma o primeiro citado (A); ISTO anuncia (catáfora) e ISSO retoma (anáfora).",
            "Operadores argumentativos (Koch): 'até mesmo' marca o argumento mais forte; em 'X, mas Y' e 'Embora X, Y', prevalece a tese de Y.",
            "Coesão ≠ Coerência: há textos coerentes sem conectivos explícitos e textos aparentemente coesos, mas sem sentido lógico.",
            "Variações: diatópica (lugar), diastrática (grupo social/profissão), diafásica (situação/formalidade), diacrônica (tempo histórico) e diamésica (fala vs. escrita).",
        ],
    },
    # =========================================================================
    # MÓDULO PT-02
    # =========================================================================
    {
        "id": "pt-02",
        "discipline": "portugues",
        "discipline_label": "Língua Portuguesa",
        "order": 2,
        "title": "Fonologia, Ortografia (Acordo Ortográfico), Hífen, Léxico e Figuras de Linguagem",
        "subtitle": "Contagem de letras/fonemas/dígrafos, acentuação, hífen, ortografia de alta incidência, porquês, parônimos e estilística.",
        "priority": "Alta",
        "estimated_minutes": 55,
        "edital_items": [
            "Fonologia: relações entre letras e fonemas, dígrafos consonantais e vocálicos, encontros vocálicos e consonantais",
            "Regras de acentuação gráfica e reformas do Acordo Ortográfico da Língua Portuguesa",
            "Emprego do hífen segundo o Novo Acordo Ortográfico",
            "Ortografia oficial (s/z, x/ch, g/j, ss/ç/sc), emprego dos porquês, sinônimos, antônimos, homônimos e parônimos",
            "Denotação, conotação e figuras de linguagem",
        ],
        "sections": [
            {
                "id": "pt02-s1",
                "heading": "1. Fonologia: Letras, Fonemas, Dígrafos e Encontros (Clássico FUNDATEC)",
                "body_md": """A contagem exata de **letras, fonemas, dígrafos e encontros vocálicos/consonantais** aparece com altíssima frequência nas provas da FUNDATEC.

### Regras de Contagem de Fonemas (Bechara / Cegalla)
- **Letra** é o sinal gráfico; **Fonema** é a unidade sonora distintiva.
- **`h` inicial:** não representa fonema (`-1` fonema). Ex.: *hoje* = 4L / 3F; *hora* = 4L / 3F.
- **`x` com som de `/ks/` (dífono):** 1 letra representa **2 fonemas** (`+1` fonema). Ex.: *táxi* = 4L / 5F; *fixo* = 4L / 5F; *tóxico* = 6L / 7F.
- **Dígrafos consonantais** (2 letras = 1 fonema, `-1` fonema cada): `ch, lh, nh, rr, ss, sc, sç, xc, xs` e **`gu / qu` somente antes de `e/i` quando o `u` NÃO é pronunciado** (*guerra, queijo* = dígrafo; *tranquilo, linguiça, quase, água* = **NÃO** é dígrafo!).
- **Dígrafos vocálicos (nasais)** (2 letras = 1 fonema vocálico nasal, `-1` fonema cada): `am, an, em, en, im, in, om, on, um, un` quando travam sílaba antes de consoante (*campo, vento, tinta, ombro, mundo*).
  - **ATENÇÃO:** `am` e `em/en` em **final de palavra** (*cantam, também, ontem, homem, hífen*) formam **ditongo nasal decrescente** (`/ãw/`, `/ẽj/`), e **não** dígrafo vocálico! Assim, *também* tem 6L e 5F (`am` = dígrafo vocálico; `-ém` = 2 fonemas `/ẽj/`).

### Tabela de Palavras-Armadilha da FUNDATEC

| Palavra | Letras | Fonemas | Fenômenos Presentes |
|---|---:|---:|---|
| **hoje** | 4 | 3 | `h` mudo (`-1`) |
| **táxi** | 4 | 5 | `x` = `/ks/` dífono (`+1`) |
| **complexo** | 8 | 8 | dígrafo vocálico `om` (`-1`) + dífono `x` (`+1`) + enc. cons. `pl` |
| **tranquilo** | 9 | 8 | dígrafo vocálico `an` (`-1`); `qu` **NÃO** é dígrafo (`u` pronunciado); enc. cons. `tr` |
| **guitarra** | 8 | 6 | 2 dígrafos consonantais: `gu` (`-1`) e `rr` (`-1`) |
| **piscina** | 7 | 6 | dígrafo consonantal `sc` (`-1`) — **não** é encontro consonantal! |
| **exceção** | 7 | 6 | dígrafo consonantal `xc` (`-1`) + ditongo nasal `ão` |
| **crescimento** | 11 | 9 | enc. cons. `cr` + dígrafo cons. `sc` (`-1`) + dígrafo voc. `en` (`-1`) |
| **também** | 6 | 5 | dígrafo vocálico `am` (`-1`) + ditongo nasal final `ém` (`/ẽj/`) |

### Encontros Vocálicos e Consonantais
- **Ditongo:** vogal + semivogal (decrescente: *pai, céu, herói, gratuito* → `gra-tui-to`, **não** é hiato!) ou semivogal + vogal (crescente: *história, água, série*) na **mesma sílaba**.
- **Tritongo:** semivogal + vogal + semivogal na mesma sílaba (*Pa-ra-guai, sa-guão, en-xá-guem*).
- **Hiato:** duas vogais em **sílabas separadas** (*sa-ú-de, pa-ís, ca-ir, ru-im, co-or-de-nar*).
- **Encontro consonantal:** sequência de duas consoantes **ambas pronunciadas** — perfeito/inseparável (*pra-to, blo-co*) ou imperfeito/separável (*ap-to, rit-mo, ad-vo-ga-do*).""",
                "fundatec_trap": "Três armadilhas favoritas da FUNDATEC: (1) chamar `sc`/`xc`/`ch` de encontro consonantal (são **dígrafos**!); (2) contar `qu` em *tranquilo/quase* ou `gu` em *linguiça/água* como dígrafo (só é dígrafo se o `u` for mudo!); (3) esquecer que em *complexo*, *om* tira 1 fonema e *x* (`/ks/`) soma 1, resultando em 8 letras e 8 fonemas.",
            },
            {
                "id": "pt02-s2",
                "heading": "2. Acentuação Gráfica e Reformas do Acordo Ortográfico",
                "body_md": """A FUNDATEC costuma cobrar duas habilidades: identificar grafias corretas pós-Acordo Ortográfico e agrupar palavras acentuadas **pela mesma regra**.

### Quadro-Resumo das Regras de Acentuação (Cegalla / Bechara)

| Regra | Condição | Exemplos | Observações Críticas |
|---|---|---|---|
| **Proparoxítonas** | **Todas** são acentuadas | *médico, público, ínterim, déficit, lâmpada* | Atenção à prosódia: *ínterim* e *protótipo* são proparoxítonas; *rubrica* e *gratuito* são paroxítonas (sem acento!) |
| **Paroxítonas** | Terminadas em `l, i(s), n, u(s), r, x, ps, ã(s), ão(s), um/uns, on/ons` + **ditongo oral** (seguido ou não de `s`) | *fácil, júri, hífen, vírus, caráter, tórax, bíceps, ímã, órgão, álbum, elétron, história, série, túneis* | **NÃO** acentua paroxítonas terminadas em `-ens` (*hifens, itens, jovens, polens*)! |
| **Oxítonas** | Terminadas em `a(s), e(s), o(s), em, ens` | *sofá, café, cipó, também, parabéns* | Oxítonas em `i(s)` ou `u(s)` (ex.: *caqui, urubu*) não levam acento, salvo hiato (*país, baú*) |
| **Monossílabos tônicos** | Terminados em `a(s), e(s), o(s)` | *pá, pé, mês, pó, nós* | Monossílabo em `-em` não leva acento (*tem, vem*), salvo diferencial de plural (*têm, vêm*) |
| **Ditongos abertos (`éi, éu, ói`)** | Apenas em **oxítonas** e **monossílabos** | *herói, papéis, anéis, chapéu, céu, dói* | **CAIU** em paroxítonas: *ideia, assembleia, heroico, jiboia, boia, estreia, plateia* |
| **Hiatos (`i` e `u` tônicos)** | 2ª vogal do hiato, sozinha na sílaba ou com `s` | *sa-ú-de, pa-ís, ba-ú, e-go-ís-ta, con-te-ú-do* | **NÃO** acentua antes de `nh` (*rainha, bainha*) nem em **paroxítonas após ditongo decrescente** (*feiura, baiuca, bocaiuva*) |

### O que Mudou e o que Ficou nos Acentos Diferenciais (Acordo de 2009)
- **Abolidos:** *oo/ee* (*voo, enjoo, leem, veem, creem, deem*), trema (*linguiça, tranquilo, cinquenta, consequência*), diferenciais *para* (verbo), *pelo* (subst.), *pera*, *polo*, *coa*.
- **Mantidos (obrigatórios):**
  - **`pôde`** (pretérito perfeito) vs. `pode` (presente);
  - **`pôr`** (verbo) vs. `por` (preposição);
  - **`têm / vêm`** (3ª p. plural) vs. `tem / vem` (3ª p. singular);
  - Compostos de *ter/vir*: **`mantém / intervém`** (singular, acento agudo) vs. **`mantêm / intervêm`** (plural, circunflexo).
- **Facultativo:** **`fôrma`** (molde) vs. `forma`.""",
                "fundatec_trap": "Jamais coloque *país* (regra do **hiato**) no mesmo grupo de *café* (**oxítona**), nem *história* (**paroxítona terminada em ditongo crescente**) no mesmo grupo de *médico* (**proparoxítona**). E atenção: *hífen* tem acento, mas seu plural **hifens** e a palavra **itens** NÃO têm acento!",
            },
            {
                "id": "pt02-s3",
                "heading": "3. Emprego do Hífen no Novo Acordo Ortográfico",
                "body_md": """As regras do hífen com prefixos obedecem a uma lógica simples de **atração/repulsão de letras iguais e diferentes** mais um grupo enxuto de prefixos especiais.

### A. Regra Geral de Prefixação
*(anti-, auto-, contra-, extra-, infra-, intra-, macro-, micro-, mini-, neo-, proto-, pseudo-, semi-, sobre-, super-, hiper-, inter-, ultra-, tele-, video-)*

| Encontro entre Prefixo e 2º Elemento | Regra | Exemplos Corretos (VOLP) |
|---|---|---|
| **Letras IGUAIS** (vogal+vogal ou consoante+consoante) | **USA hífen** | *anti-inflamatório, micro-ondas, contra-ataque, inter-regional, super-resistente, sub-bibliotecário* |
| **Antes de `h`** | **USA hífen** | *anti-higiênico, super-homem, sobre-humano, pré-história* |
| **Vogais DIFERENTES** | **JUNTA sem hífen** | *autoestima, infraestrutura, extraoficial, semianalfabeto, videoaula, autoescola* |
| **Vogal + `r` ou `s`** | **JUNTA e DOBRA (`rr`/`ss`)** | *autorretrato, antirracismo, contrassenha, ultrassom, minissaia, semirreta* |
| **Consoante + vogal** (ou consoantes diferentes) | **JUNTA sem hífen** | *hiperativo, interestadual, superinteressante, subemprego* |

### B. Prefixos Especiais Obrigatórios
- **`co-`:** junta-se **quase sempre**, mesmo diante de `o`, e absorve o `h` (*coordenar, cooperar, coautor, coabitar, coerdeiro*).
- **`re-` e `pre-`/`pro-` átonos:** juntam-se sem hífen (*reeleger, reerguer, preencher, reaver*).
- **`pré-`, `pró-`, `pós-` (tônicos, acentuados):** **SEMPRE com hífen** (*pré-requisito, pós-graduação, pró-reitor*).
- **`ex-`, `vice-`, `soto-`, `além-`, `aquém-`, `recém-`, `sem-`:** **SEMPRE com hífen** (*ex-servidor, vice-diretor, recém-nascido, além-mar, sem-teto*).
- **`sub-` e `sob-`:** hífen antes de `b`, `h` e **`r`** (*sub-base, sub-humano, sub-reitor, sub-região*; sem hífen em *subemprego, subsecretário*).
- **`circum-` e `pan-`:** hífen antes de **vogal, `h`, `m`, `n`** (*pan-americano, circum-navegação*).
- **`mal-` e `bem-`:** `mal-` leva hífen antes de **vogal, `h`, `l`** (*mal-estar, mal-humorado, mal-limpo*; mas *malcriado, malfeito*); `bem-` leva hífen quando o 2º elemento tem vida autônoma (*bem-vindo, bem-estar, bem-humorado*; exceções consolidadas: *benfeito, benfeitor, benquerer*).

### C. Palavras Compostas
- **Sem elemento de ligação:** usam hífen quando formam unidade semântica (*guarda-chuva, segunda-feira, decreto-lei, beija-flor, arco-íris*).
- **Com elemento de ligação (preposição/artigo):** **SEM hífen** (*dia a dia, fim de semana, pé de moleque, mão de obra*). **Exceções consagradas:** *água-de-colônia, cor-de-rosa, pé-de-meia, mais-que-perfeito, à queima-roupa* e **espécies botânicas/zoológicas** (*bem-te-vi, pimenta-do-reino, erva-doce*).""",
                "fundatec_trap": "A FUNDATEC insiste em grafias pré-Acordo para derrubar o candidato: *infra-estrutura* (errado → **infraestrutura**), *auto-estima* (errado → **autoestima**), *anti-racismo* (errado → **antirracismo**), *dia-a-dia* (errado → **dia a dia**) e *microondas* (errado → **micro-ondas**).",
            },
            {
                "id": "pt02-s4",
                "heading": "4. Ortografia Oficial, Os 4 Porquês, Homônimos e Parônimos",
                "body_md": """### Emprego de Letras de Alta Incidência em Prova
- **`s` vs. `z`:**
  - Use **`s`** em: adjetivos pátrios/títulos `-ês/-esa` (*português, duquesa*), adjetivos `-oso/-osa` (*rigoroso*), verbos *pôr* e *querer* (*pôs, quiser, pusesse*), após ditongo (*coisa, lousa, maisena, pousar*), e verbos em **`-isar`** quando a palavra primitiva já tem `s` (*análise → analisar*; *pesquisa → pesquisar*; *paralisia → paralisar*).
  - Use **`z`** em: substantivos abstratos derivados de adjetivos em `-ez/-eza` (*escassez, lucidez, certeza*) e verbos em **`-izar`** quando a palavra primitiva não tem `s` (*atual → atualizar*; *otimizar*).
- **`g` vs. `j`:**
  - **`g`** em `-ágio, -égio, -ígio, -ógio, -úgio` (*privilégio, estágio, litígio*) e `-agem, -igem, -ugem` (*viagem* [subst.], *coragem, ferrugem* — exceções: *pajem, lambujem*).
  - **`j`** em verbos terminados em `-jar` (*viajem* [verbo], *enferrujem*), palavras de origem tupi/africana/árabe (*jiboia, canjica, jenipapo*) e derivados de palavras com `j` (*jeito, rejeitar, laranjeira, lojista, sarjeta*).
- **`x` vs. `ch`:** **`x`** após ditongo (*caixa, faixa, peixe, frouxo* — exceto *recauchutar, guache*), após `en-` (*enxada, enxurrada, enxergar* — exceto *encher* e *encharcar*), após `me-` (*mexer, mexerica* — exceto *mecha*).
- **`ss` / `ç` / `s`:** derivados de `-ceder/-gredir/-mitir/-cutir` → **`ss`** (*concessão, agressão, emissão, discussão*); derivados de `-ter` → **`tenção`** (*manutenção, retenção*); derivados de `-nder/-verter/-pelir/-correr` → **`s`** (*compreensão, ascensão, conversão, expulsão, excursão*). Atenção às campeãs de erro: **exceção, obsessão, pretensão, empecilho, beneficente, adivinhar, privilégio**.

### Os 4 Porquês (Teste de Substituição Infalível)

| Forma | Classe / Uso | Substituição-Teste | Exemplo |
|---|---|---|---|
| **por que** | Pergunta direta ou indireta; ou preposição + pronome relativo | *por qual motivo* / *pelo(a) qual* | *Não sei **por que** atrasou.* / *O caminho **por que** passei.* |
| **por quê** | Fim de frase ou imediatamente antes de pontuação forte | *por qual motivo* (em posição tônica) | *O servidor faltou e não explicou **por quê**.* |
| **porque** | Conjunção explicativa ou causal | *pois / visto que / já que* | *Estudei bastante **porque** o edital exige excelência.* |
| **porquê** | Substantivo (sempre com determinante: *o, um, este, meus*) | *o motivo / a razão* | *O diretor esclareceu o **porquê** da retificação.* |

### Homônimos e Parônimos Favoritos da FUNDATEC
- **Sessão** (reunião/tempo de exibição) | **Seção** (divisão/setor) | **Cessão** (ato de ceder).
- **Ratificar** (confirmar) ≠ **Retificar** (corrigir).
- **Iminente** (prestes a ocorrer) ≠ **Eminente** (ilustre, elevado).
- **Infringir** (violar norma/lei) ≠ **Infligir** (aplicar pena/castigo).
- **Descriminar** (inocentar, tirar crime) ≠ **Discriminar** (distinguir, segregar).
- **Mandado** (ordem judicial) ≠ **Mandato** (período de exercício político/cargo).
- **Deferir** (conceder, aprovar) ≠ **Diferir** (adiar ou ser diferente).
- **Concerto** (apresentação musical/acordo) ≠ **Conserto** (reparo).
- **Censo** (recenseamento) ≠ **Senso** (juízo, discernimento).""",
                "fundatec_trap": "A banca explora incansavelmente *viagem* (substantivo com **g**) vs. *viajem* (verbo com **j**), *ratificar* (confirmar) vs. *retificar* (corrigir), *por que* pronome relativo (= *pelo qual*, sem estar em pergunta!) e grafias falsas como *analizar*, *excessão*, *previlégio* e *beneficiente*.",
            },
            {
                "id": "pt02-s5",
                "heading": "5. Denotação, Conotação e Figuras de Linguagem",
                "body_md": """- **Denotação (sentido literal):** emprego objetivo, referencial e dicionarizado da palavra (*"O coração bombeia sangue."*). Predomina em textos científicos, jurídicos e técnicos.
- **Conotação (sentido figurado):** emprego expressivo, simbólico ou metafórico dependente do contexto (*"O servidor atua no coração da diretoria."*).

### Quadro das Principais Figuras de Linguagem Cobradas pela FUNDATEC

| Categoria | Figura | Conceito Essencial | Exemplo Claro |
|---|---|---|---|
| **Palavras** | **Metáfora** | Comparação **implícita** por semelhança (sem conectivo comparativo) | *"O algoritmo é o cérebro da plataforma."* |
| **Palavras** | **Comparação (Símile)** | Comparação **explícita** com conectivo (*como, tal qual, feito*) | *"O código rodou rápido **como** um raio."* |
| **Palavras** | **Metonímia** | Substituição por **contiguidade real** (autor/obra, parte/todo, continente/conteúdo, marca/produto) | *"Li **Machado de Assis** no fim de semana."* / *"Bebeu dois **copos**."* |
| **Pensamento** | **Antítese** | Aproximação de ideias **opostas que coexistem** sem contradição lógica | *"Enquanto uns **avançam**, outros **recuam**."* |
| **Pensamento** | **Paradoxo (Oxímoro)** | **Contradição lógica** aplicada simultaneamente ao mesmo referente | *"Um **silêncio ensurdecedor** tomou a sala."* |
| **Pensamento** | **Ironia** | Dizer o oposto do que se pensa com intenção crítica ou sarcástica | *"Que sistema **eficiente**: travou três vezes em cinco minutos."* |
| **Pensamento** | **Eufemismo** | Suavização de uma ideia dura, trágica ou desagradável | *"O antigo docente **partiu para a eternidade**."* |
| **Pensamento** | **Hipérbole** | Exagero intencional para enfatizar uma ideia | *"Revisei esse edital **milhões de vezes**."* |
| **Pensamento** | **Prosopopeia (Personificação)** | Atribuição de ações ou sentimentos humanos a seres inanimados | *"O relógio **zombava** da pressa dos candidatos."* |
| **Sintaxe** | **Elipse** | Omissão de termo não expresso, mas recuperável pelo contexto | *"[Nós] Estudaremos sintaxe pela manhã."* |
| **Sintaxe** | **Zeugma** | Omissão de termo **já expresso anteriormente** na frase (espécie de elipse) | *"Eu prefiro Python; minha colega, [prefere] SQL."* |
| **Sintaxe** | **Anáfora** | Repetição intencional de palavra/expressão no início de frases ou versos | *"**É preciso** ler, **é preciso** revisar, **é preciso** praticar."* |
| **Sintaxe** | **Pleonasmo** | Redundância (estilística quando expressiva; viciosa se acidental) | Estilístico: *"Vi claramente visto."* / Vicioso: *"subir para cima"*. |""",
                "fundatec_trap": "As duas trocas mais exploradas pela FUNDATEC são: (1) **Antítese vs. Paradoxo** — na antítese os opostos convivem sem absurdo lógico (*dia e noite*); no paradoxo há contradição numa só realidade (*fogo frio*, *silêncio ensurdecedor*); (2) **Metáfora vs. Metonímia** — metáfora baseia-se em semelhança; metonímia, em relação objetiva de contiguidade (*ler Bechara*, *ter um teto*).",
            },
        ],
        "quick_review": [
            "Contagem de fonemas: h inicial (-1), dígrafos consonantais/vocálicos (-1 cada), x com som de /ks/ (+1); qu/gu só são dígrafos se o 'u' NÃO for pronunciado.",
            "Complexo = 8L/8F (om -1, x +1); Tranquilo = 9L/8F (an -1, qu não é dígrafo); Guitarra = 8L/6F (gu -1, rr -1); Táxi = 4L/5F.",
            "Acordo Ortográfico: caiu acento de ideia/assembleia/heroico, voo/leem/veem, feiura e do trema; mantiveram-se pôde, pôr, têm, vêm, mantém/mantêm.",
            "Paroxítonas em -ens (hifens, itens, jovens) NÃO levam acento; país/saúde/conteúdo/egoísta seguem a regra do hiato (não a das oxítonas/paroxítonas).",
            "Hífen: iguais separam (micro-ondas, anti-inflamatório), diferentes juntam (autoestima, infraestrutura), vogal + r/s dobra (contrassenha, antirracismo); pré-/pós-/pró-/ex-/vice-/recém- sempre têm hífen; co- quase nunca.",
            "Porquês: por que (pergunta ou 'pelo qual'), por quê (fim de frase), porque (conjunção = pois), porquê (substantivo com determinante).",
            "Parônimos de ouro: ratificar (confirmar) ≠ retificar (corrigir); infringir (violar lei) ≠ infligir (aplicar pena); iminente (próximo) ≠ eminente (ilustre); viagem (subst.) ≠ viajem (verbo).",
            "Figuras: metáfora (semelhança implícita) ≠ metonímia (contiguidade); antítese (oposição compatível) ≠ paradoxo (contradição lógica); zeugma = elipse de termo já citado.",
        ],
    },
    # =========================================================================
    # MÓDULO PT-03
    # =========================================================================
    {
        "id": "pt-03",
        "discipline": "portugues",
        "discipline_label": "Língua Portuguesa",
        "order": 3,
        "title": "Morfologia, Estrutura e Formação de Palavras e Vozes Verbais",
        "subtitle": "As 10 classes gramaticais, valores morfossintáticos de 'QUE' e 'SE', correlação verbal, processos de formação e conversão de vozes.",
        "priority": "Alta",
        "estimated_minutes": 60,
        "edital_items": [
            "Classes de palavras (substantivo, artigo, adjetivo, numeral, pronome, verbo, advérbio, preposição, conjunção, interjeição): flexões e valores semânticos",
            "Valores morfossintáticos das partículas 'QUE' e 'SE'",
            "Verbos: tempos, modos, formas nominais, verbos irregulares/abundantes e correlação verbal",
            "Estrutura e formação de palavras (morfemas, derivação e composição)",
            "Vozes verbais (ativa, passiva analítica, passiva sintética, reflexiva) e transposição rigorosa entre vozes",
        ],
        "sections": [
            {
                "id": "pt03-s1",
                "heading": "1. As 10 Classes Gramaticais: Flexões, Valores Semânticos e Pegadinhas",
                "body_md": """A morfologia estuda a estrutura, a classificação e as flexões das palavras em **6 classes variáveis** (Substantivo, Artigo, Adjetivo, Numeral, Pronome, Verbo) e **4 classes invariáveis** (Advérbio, Preposição, Conjunção, Interjeição).

### Pontos de Alta Incidência na FUNDATEC (Bechara / Cunha & Cintra)

1. **Posição do Adjetivo e Mudança de Sentido:**
   - Anteposto ao substantivo, o adjetivo costuma assumir valor **subjetivo/figurado**; posposto, valor **objetivo/descritivo**.
   - Ex.: *grande homem* (admirável) ≠ *homem grande* (estatura); *pobre rapaz* (coitado) ≠ *rapaz pobre* (sem recursos); *certo candidato* (indefinido) ≠ *candidato certo* (correto).
2. **Plural de Compostos (resumo operacional):**
   - **Substantivo + Substantivo / Adjetivo / Numeral:** variam os dois (*couves-flores, decretos-leis, sextas-feiras*). Se o 2º limita/especifica o 1º, pode variar só o 1º (*salários-família, navios-escola*).
   - **Verbo / Advérbio / Palavra Invariável + Substantivo:** varia só o 2º (*guarda-chuvas, abaixo-assinados, alto-falantes*).
   - **Ligados por preposição:** varia só o 1º (*pés de moleque, mulas sem cabeça*).
   - **Adjetivos compostos:** varia só o último (*luso-brasileiros, político-pedagógicos*); **invariáveis** quando há cor + substantivo (*azul-marinho, azul-celeste, verde-garrafa*) e em *surdo-mudo* (variam ambos: *surdos-mudos*).
3. **Advérbio vs. Adjetivo/Pronome:**
   - **`meio`:** advérbio (= *um pouco*) é **invariável** (*"Ela ficou **meio** cansada"*); numeral/adjetivo varia (*"Bebeu **meia** taça"*).
   - **`bastante`:** advérbio (= *muito*, modifica verbo/adjetivo/advérbio) é **invariável** (*"Estão **bastante** preparados"*); pronome/adjetivo (= *muitos*, modifica substantivo) **varia** (*"Trouxeram **bastantes** provas"*).
   - **`todo` vs. `todo o`:** *todo campus* = qualquer campus; *todo o campus* = o campus inteiro.
4. **Pronomes Pessoais — Caso Reto vs. Oblíquo:**
   - **`eu / tu`** exercem função de **sujeito**, inclusive de infinitivo (*"Trouxe o edital para **eu** ler"* — jamais *"para mim ler"*!).
   - **`mim / ti`** vêm sempre preposicionados e **não** podem ser sujeito (*"Entre **mim** e **ti** não há dúvidas"*; *"Ler o edital é fácil para **mim**"* — aqui o sujeito é *"Ler o edital"*).
   - **`o / a / os / as`** = Objeto Direto (*"Vi-o"*); **`lhe / lhes`** = Objeto Indireto (*"Entreguei-lhe o ofício"*, *"Obedeci-lhe"*).""",
                "fundatec_trap": "A armadilha clássica: *'Ficou difícil para **mim** resolver o problema.'* Se existe um verbo no infinitivo cujo sujeito é a 1ª pessoa (*resolver*), use **eu** (*para **eu** resolver*). Só use **mim** quando o verbo não tiver *eu* como sujeito (*'Resolver o problema é fácil para **mim**.'*).",
            },
            {
                "id": "pt03-s2",
                "heading": "2. Valores Morfossintáticos do 'QUE' e do 'SE' (Campeão FUNDATEC)",
                "body_md": """Identificar a classificação morfológica e sintática de **`que`** e **`se`** em ocorrências destacadas do texto é marca registrada das provas da FUNDATEC.

### A. Mapa Definitivo do "QUE"

| Classificação | Como Reconhecer (Teste Prático) | Exemplo |
|---|---|---|
| **Pronome Relativo** | Retoma substantivo/pronome anterior; substituível por ***o qual / a qual / os quais / as quais***; introduz oração adjetiva | *"O sistema **que** (= o qual) desenvolvemos entrou em produção."* |
| **Conjunção Integrante** | Introduz oração subordinada substantiva; **toda a oração** pode ser trocada por ***ISSO*** | *"A banca confirmou **que** a prova será pela manhã."* (= confirmou ISSO) |
| **Conjunção Adverbial Consecutiva** | Aparece após intensificadores (*tão, tanto, tal, tamanho*) indicando consequência | *"O texto era **tão** claro **que** ninguém teve dúvidas."* |
| **Conjunção Coordenativa Explicativa** | Equivale a ***pois / porque*** (frequentemente após imperativo ou hipótese) | *"Revise a sintaxe, **que** (= pois) ela tem alto peso."* |
| **Partícula Expletiva / de Realce** | Pode ser retirada (sozinha ou com *é*) sem prejuízo sintático | *"Os analistas **é que** conduziram a migração."* |
| **Advérbio de Intensidade** | Equivale a ***quão*** antes de adjetivo ou advérbio | *"**Que** (= quão) rápido passou o semestre!"* |
| **Substantivo** | Precedido de determinante; leva acento circunflexo | *"A questão tinha um **quê** de ambiguidade."* |

### B. Mapa Definitivo do "SE"

| Classificação | Como Reconhecer (Teste Prático) | Exemplo |
|---|---|---|
| **Pronome Apassivador (PA)** | Com verbo **VTD ou VTDI** (3ª p.); aceita conversão para voz passiva analítica; verbo **concorda com o sujeito paciente** | *"**Publicaram-se** os editais."* (= Os editais foram publicados) |
| **Índice de Indeterminação do Sujeito (IIS)** | Com verbo **VI, VTI ou VL** (3ª p. singular); **NÃO** vai à passiva analítica; verbo fica **preso no singular** | *"**Precisa-se** de técnicos."* / *"**Trata-se** de normas."* / *"**Vive-se** bem aqui."* |
| **Conjunção Integrante** | Introduz oração substantiva (dúvida/interrogação indireta); troca-se a oração por ***ISSO*** | *"Não sabemos **se** o prazo será prorrogado."* (= não sabemos ISSO) |
| **Conjunção Condicional** | Equivale a ***caso / desde que*** (oração adverbial condicional) | *"**Se** estudarmos com método, atingiremos a meta."* |
| **Pronome Reflexivo / Recíproco** | Sujeito pratica e recebe a ação (*a si mesmo* / *um ao outro*) | *"O servidor **capacitou-se**."* / *"Os colegas **cumprimentaram-se**."* |
| **Parte Integrante do Verbo (PIV)** | Obrigatório em verbos essencialmente pronominais (*arrepender-se, queixar-se, orgulhar-se*) | *"Ninguém **se arrependeu** do esforço."* |
| **Partícula Expletiva / de Realce** | Com verbos intransitivos de movimento/estado; retirável | *"O tempo **passou-se** depressa."* / *"**Foi-se** embora."* |""",
                "fundatec_trap": "Nunca confunda **`que` conjunção integrante** (troque a oração toda por *ISSO*) com **`que` pronome relativo** (troque apenas o *que* por *o qual*). No **`se`**, olhe imediatamente para a **transitividade do verbo**: tem preposição obrigatória (VTI) ou não pede objeto (VI/VL)? É **IIS** (singular obrigatório). Pede objeto direto sem preposição (VTD/VTDI)? É **PA** (concorda com o sujeito!).",
            },
            {
                "id": "pt03-s3",
                "heading": "3. Verbos: Tempos, Modos, Verbos Irregulares e Correlação Verbal",
                "body_md": """### Valores Semânticos dos Principais Tempos Verbais
- **Presente do Indicativo:** fato atual, verdade atemporal/científica (*"A água ferve a 100 °C"*), hábito ou presente histórico.
- **Pretérito Perfeito do Indicativo:** ação pontual e **concluída** no passado (*"O IFFar publicou o edital."*).
- **Pretérito Imperfeito do Indicativo:** ação **habitual, contínua ou inacabada** no passado (*"Ele revisava questões toda noite"*), ou tom de cortesia (*"Queria uma informação."*).
- **Pretérito Mais-que-Perfeito:** passado **anterior a outro passado** (*"Quando cheguei, a reunião já **começara** / **tinha começado**."*).
- **Futuro do Pretérito:** fato posterior a um momento passado, hipótese condicionada (*"Estudaria mais se tivesse tempo"*) ou polidez (*"Poderia verificar?"*).

### Verbos Irregulares Campeões de Erro (Futuro e Imperfeito do Subjuntivo)

| Infinitivo | Futuro do Subjuntivo (`quando / se...`) | Pret. Imperfeito do Subj. (`se...`) | Atenção! |
|---|---|---|---|
| **Ver** (e *rever, prever*) | *vir, vires, vir, virmos, virem* | *visse, vissem* | **NUNCA** *"se eu ver / prever"* → *se eu **vir / previr*** |
| **Vir** (e *intervir, convir*) | *vier, vieres, vier, viermos, vierem* | *viesse, viessem* | **NUNCA** *"quando intervir"* → *quando **intervier*** |
| **Ter** (e *manter, reter, obter*) | *tiver, mantiver, retiver, obtiver* | *tivesse, mantivesse* | **NUNCA** *"se manter"* → *se **mantiver*** |
| **Pôr** (e *propor, compor, repor*) | *puser, propuser, compuser, repuser* | *pusesse, propusesse* | **NUNCA** *"se propor"* → *se **propuser*** |
| **Requerer** | *requerer, requererem* | *requeresse* | Presente Ind.: *eu **requeiro*** (não *requero*!); Pret. Perf.: *requeri* |

### Correlação Verbal Obrigatória (Cegalla / Bechara)
- **Presente do Indicativo → Presente do Subjuntivo:** *"Exijo que todos **cumpram** o horário."*
- **Pretérito Perfeito/Imperfeito do Indicativo → Pretérito Imperfeito do Subjuntivo:** *"Exigi que todos **cumprissem** o horário."*
- **Pretérito Imperfeito do Subjuntivo → Futuro do Pretérito:** *"Se a equipe **testasse** o módulo, **evitaria** falhas."*
- **Futuro do Subjuntivo → Futuro do Presente:** *"Se a equipe **testar** o módulo, **evitará** falhas."*

### Verbos Abundantes (Duplo Particípio)
- Com auxiliares **`ter` / `haver`** (voz ativa) → particípio **regular** (`-ado / -ido`): *"A equipe tinha **entregado / imprimido / aceitado / pagado** o relatório."*
- Com auxiliares **`ser` / `estar`** (voz passiva) → particípio **irregular**: *"O relatório foi **entregue / impresso / aceito / pago**."*
- *Exceções modernas (Cegalla/Bechara):* *ganho, gasto e pago* já são amplamente aceitos também com *ter/haver*; *trazer* e *chegar* **só têm particípio regular** (*trazido, chegado* — nunca *"tinha trago"* ou *"tinha chego"*!).""",
                "fundatec_trap": "A FUNDATEC testa à exaustão derivados de *ver, vir, ter e pôr* no futuro do subjuntivo: *'se ele **manter**'*, *'quando ela **intervir**'*, *'se você **ver**'* e *'se o conselho **propor**'* são **ERROS GRAVES**. Corretos: **mantiver, intervier, vir, propuser**. Também evite misturar *se + imperfeito do subjuntivo* com *futuro do presente* (*'Se estudasse, passará'* → errado; correto: **passaria**).",
            },
            {
                "id": "pt03-s4",
                "heading": "4. Estrutura e Formação de Palavras (Bechara / Cegalla)",
                "body_md": """### Elementos Mórficos (Estrutura das Palavras)
- **Radical:** núcleo portador do sentido básico (*pedr-a, pedr-eiro, em-pedr-ar*).
- **Vogal Temática (VT):** liga o radical às desinências; nos verbos indica a conjugação (`-a-` 1ª, `-e-` 2ª, `-i-` 3ª). **Tema = Radical + VT** (*cant-a-*, *vend-e-*, *part-i-*).
- **Afixos:** **prefixos** (antes do radical: ***in**-feliz*) e **sufixos** (depois do radical: *feliz-**mente***).
- **Desinências:** nominais de gênero (`-o/-a`) e número (`-s`), ou verbais de modo-tempo (`-va-, -ra-, -sse-`) e número-pessoa (`-mos, -is, -m`).
- **Vogais e Consoantes de Ligação:** elementos puramente eufônicos, sem valor semântico (*cafe**t**eira, gas**ô**metro, paul**a**da, cha**l**eira*).

### Processos de Formação de Palavras

| Processo | Definição Operacional | Exemplos Clássicos |
|---|---|---|
| **Derivação Prefixal** | Acréscimo apenas de prefixo | *refazer, desleal, incapaz, prever* |
| **Derivação Sufixal** | Acréscimo apenas de sufixo | *livraria, rapidamente, escolar, atualizar* |
| **Derivação Prefixal e Sufixal** | Acréscimo de prefixo e sufixo **independentes** (retirando um, a palavra continua existindo) | *infelizmente* (*infeliz* / *felizmente*), *deslealdade* (*desleal* / *lealdade*), *desigualdade* |
| **Derivação Parassintética** | Acréscimo **simultâneo e inseparável** de prefixo + sufixo (retirar um gera palavra inexistente!) | *anoitecer*, *envelhecer*, *amadurecer*, *emudecer*, *ajoelhar*, *engavetar* |
| **Derivação Regressiva (Deverbal)** | Redução de um verbo para formar **substantivo abstrato que indica ação** | *combater → combate*, *atacar → ataque*, *resgatar → resgate*, *debater → debate*, *buscar → busca* |
| **Derivação Imprópria (Conversão)** | Mudança de classe gramatical **sem alterar a forma** da palavra | *"o **jantar**"* (verbo → subst.), *"um **não** firme"* (adv. → subst.), *"o **verde** da mata"* (adj. → subst.) |
| **Composição por Justaposição** | União de dois ou mais radicais **sem perda ou alteração fonética** | *passatempo, girassol, guarda-chuva, pontapé, segunda-feira* |
| **Composição por Aglutinação** | União de radicais **com fusão/perda fonética** | *planalto* (plano+alto), *aguardente* (água+ardente), *embora* (em+boa+hora), *fidalgo* (filho+de+algo), *vinagre* (vinho+acre) |
| **Outros Processos** | **Hibridismo** (línguas diferentes), **Sigla**, **Abreviação**, **Onomatopeia** | *automóvel / burocracia* (hibrid.), *IFFar* (sigla), *foto / moto* (abrev.), *tique-taque* (onomat.) |""",
                "fundatec_trap": "O teste infalível entre **Parassíntese** e **Prefixal + Sufixal**: tape o prefixo e depois tape o sufixo. Em *envelhecer*, não existem *envelho* nem *velhecer* → **parassíntese**. Em *infelizmente*, existem *infeliz* e *felizmente* → **prefixal e sufixal**. Já na **derivação regressiva**, lembre-se: se o substantivo designa **objeto/ser concreto** (*âncora → ancorar*, *planta → plantar*), o verbo deriva do substantivo (sufixal), e NÃO o contrário!",
            },
            {
                "id": "pt03-s5",
                "heading": "5. Vozes Verbais e Conversão Rigorosa (Ativa ↔ Passiva)",
                "body_md": """A voz verbal expressa a relação entre o sujeito e a ação verbal:
1. **Voz Ativa:** sujeito pratica a ação (*"A reitoria **publicou** o edital."*).
2. **Voz Passiva Analítica:** sujeito sofre a ação (`sujeito paciente + auxiliar ser/estar/ficar + particípio + [agente da passiva]`): *"O edital **foi publicado** pela reitoria."*
3. **Voz Passiva Sintética (Pronominal):** `VTD/VTDI (3ª p.) + SE (pronome apassivador) + sujeito paciente`: *"**Publicou-se** o edital."* / *"**Publicaram-se** os editais."*
4. **Voz Reflexiva (e Recíproca):** sujeito pratica e sofre a ação (*"O candidato **preparou-se**."*; recíproca: *"Os colegas **cumprimentaram-se**."*).

### Regras Invioláveis da Conversão Ativa ↔ Passiva Analítica
- **Transitividade obrigatória:** só verbos **VTD** e **VTDI** (que possuem objeto direto) aceitam voz passiva. O **Objeto Direto** da ativa torna-se o **Sujeito Paciente** da passiva; o **Sujeito Agente** da ativa torna-se o **Agente da Passiva** (introduzido por *por / pelo(a)* ou *de*).
- **Manutenção rigorosa de tempo, modo e aspecto:** o verbo auxiliar **`SER`** na passiva assume **exatamente o tempo e o modo** do verbo principal da ativa, que passa ao **particípio** concordando em gênero e número com o sujeito paciente.
- **Regra do "+1 verbo" em locuções:** se a ativa tem 1 verbo, a passiva tem 2; se a ativa tem 2 verbos, a passiva tem 3!

| Tempo / Forma na Voz Ativa | Conversão Exata para Voz Passiva Analítica |
|---|---|
| *A banca **revisa** os itens.* (Pres. Ind.) | *Os itens **são revisados** pela banca.* |
| *A banca **revisou** os itens.* (Pret. Perf.) | *Os itens **foram revisados** pela banca.* |
| *A banca **revisava** os itens.* (Pret. Imperf.) | *Os itens **eram revisados** pela banca.* |
| *A banca **revisara** o item.* (Mais-que-Perf.) | *O item **fora revisado** pela banca.* (No plural: *foram* / *tinham sido revisados*) |
| *A banca **revisará** os itens.* (Fut. Pres.) | *Os itens **serão revisados** pela banca.* |
| *A banca **revisaria** os itens.* (Fut. Pret.) | *Os itens **seriam revisados** pela banca.* |
| *A banca **estava revisando** os itens.* (Locução) | *Os itens **estavam sendo revisados** pela banca.* |
| *A banca **tinha revisado** os itens.* (Locução) | *Os itens **tinham sido revisados** pela banca.* |
| *A banca **vai revisar / deve revisar** os itens.* | *Os itens **vão ser / devem ser revisados** pela banca.* |
| *Aprovaram o recurso.* (Sujeito indeterminado) | *O recurso **foi aprovado**.* (Sem agente da passiva!) |""",
                "fundatec_trap": "Na conversão de voz ativa para passiva, a FUNDATEC sempre coloca uma alternativa que **altera o tempo ou aspecto verbal** (ex.: transformar *'estava analisando'* em *'foram analisados'* ou *'eram analisados'*, quando o correto é **'estavam sendo analisados'**). Conte os verbos: locução com 2 verbos na ativa exige **3 verbos** na passiva analítica!",
            },
        ],
        "quick_review": [
            "Use 'para EU fazer' (sujeito de infinitivo) e jamais 'para mim fazer'; 'meio' advérbio é invariável ('meio cansada'); 'bastante' varia antes de substantivo ('bastantes provas').",
            "QUE: troque por 'o qual' = Pronome Relativo; troque toda a oração por 'ISSO' = Conjunção Integrante; após 'tão/tanto/tal' = Conjunção Consecutiva.",
            "SE: com VTD/VTDI = Pronome Apassivador (concorda com sujeito: 'Publicaram-se editais'); com VTI/VI/VL = Índice de Indeterminação (fica no singular: 'Precisa-se de técnicos').",
            "Futuro do Subjuntivo dos campeões de erro: ver → vir; vir → vier; manter → mantiver; intervir → intervier; propor → propuser.",
            "Correlação verbal: Pret. Imperfeito do Subjuntivo pede Futuro do Pretérito ('Se estudasse, passaria'); Futuro do Subjuntivo pede Futuro do Presente ('Se estudar, passará').",
            "Parassíntese = prefixo e sufixo inseparáveis (envelhecer, anoitecer); Prefixal e Sufixal = afixos independentes (infelizmente, deslealdade); Aglutinação = perda fonética (planalto, aguardente).",
            "Conversão Ativa → Passiva Analítica: o verbo SER assume exatamente o tempo/modo do verbo principal da ativa, preservando locuções ('estava revisando' → 'estavam sendo revisados').",
        ],
    },
    # =========================================================================
    # MÓDULO PT-04
    # =========================================================================
    {
        "id": "pt-04",
        "discipline": "portugues",
        "discipline_label": "Língua Portuguesa",
        "order": 4,
        "title": "Sintaxe Completa: Funções, Conjunções/Nexos, Concordância, Regência, Crase, Colocação e Pontuação",
        "subtitle": "O núcleo de maior peso gramatical da FUNDATEC: nexos/conjunções, regência (Luft), crase, concordância, próclise/ênclise/mesóclise e vírgula.",
        "priority": "Alta",
        "estimated_minutes": 75,
        "edital_items": [
            "Termos essenciais, integrantes e acessórios da oração; Complemento Nominal vs. Adjunto Adnominal; Aposto e Vocativo",
            "Período composto por coordenação e subordinação; valores semânticos e substituição de conjunções/nexos; pronomes relativos",
            "Regência verbal e nominal (Celso Pedro Luft) e emprego do acento indicativo de crase",
            "Concordância verbal e nominal; colocação pronominal (próclise, mesóclise e ênclise — Bechara/Cegalla)",
            "Pontuação (vírgula, ponto e vírgula, dois-pontos, travessão) e alterações de sentido",
        ],
        "sections": [
            {
                "id": "pt04-s1",
                "heading": "1. Análise Sintática do Período Simples: Sujeito, Termos e CN vs. AA",
                "body_md": """### Classificação do Sujeito
- **Simples** (1 núcleo) | **Composto** (2+ núcleos) | **Oculto / Desinencial / Elíptico** (identificado pela desinência verbal ou contexto).
- **Indeterminado:** (1) verbo na 3ª pessoa do plural sem referente anterior (*"Atualizaram o sistema"*); (2) verbo **VI, VTI ou VL** na 3ª p. singular + **`se`** (IIS: *"Precisa-se de desenvolvedores"*).
- **Oração sem Sujeito (Sujeito Inexistente):** verbos impessoais na 3ª pessoa do singular — **`haver`** (= existir, ocorrer ou tempo decorrido), **`fazer`** (tempo decorrido ou clima), fenômenos naturais (*choveu, ventou*) e **`ser`** (horas, datas, distâncias — concorda com o numeral).

### Duelo Clássico FUNDATEC: Complemento Nominal (CN) vs. Adjunto Adnominal (AA)
Quando um termo vem **preposicionado** ligando-se a um nome, aplique os **3 critérios eliminatórios**:

| Critério | Adjunto Adnominal (AA) | Complemento Nominal (CN) | Exemplo Comparativo |
|---|---|---|---|
| **1. Classe do termo regente** | Liga-se **apenas** a **substantivo** | Liga-se a **substantivo abstrato, adjetivo ou advérbio** | *Indispensável **à equipe*** (adjetivo → sempre **CN**); *Longe **de casa*** (advérbio → sempre **CN**) |
| **2. Substantivo concreto** | **SEMPRE Adjunto Adnominal** | Nunca se liga a substantivo concreto | *Mesa **de madeira***, *caderno **do aluno*** (**AA**) |
| **3. Substantivo abstrato** | Indica o **AGENTE** (quem pratica a ação) ou posse | Indica o **PACIENTE / ALVO** (quem sofre a ação) | *A avaliação **dos técnicos*** (técnicos avaliam = **AA**) vs. *A aprovação **do projeto*** (projeto é aprovado = **CN**) |

### Aposto vs. Vocativo
- **Aposto:** termo de natureza substantiva que explica, resume, enumera ou especifica outro termo (*"Santa Maria, **cidade sede do IFFar**, receberá as provas"* — aposto explicativo, isolado por vírgulas/travessões).
- **Vocativo:** chamamento/interpelação do interlocutor; é termo independente da estrutura sujeito-predicado e vem **sempre separado por vírgula** (*"**Candidatos**, confiram o local de prova."*).""",
                "fundatec_trap": "Ao analisar um termo preposicionado ligado a substantivo abstrato (*'a crítica do autor'* vs. *'a crítica ao projeto'*), pergunte: **quem pratica e quem sofre?** Se o termo **sofre** a ação (alvo/paciente), é **Complemento Nominal** — mesmo sendo introduzido pela preposição *de* (*'a construção da ponte'* = a ponte é construída → **CN**!).",
            },
            {
                "id": "pt04-s2",
                "heading": "2. Período Composto, Conjunções/Nexos (Assunto #1 FUNDATEC) e Pronomes Relativos",
                "body_md": """A substituição de conectivos/nexos preservando **sentido e correção gramatical** é historicamente o tópico de maior incidência na FUNDATEC.

### Tabela Suprema de Conjunções e Substituições Equivalentes

| Valor Semântico | Principais Conjunções e Locuções | Atenção Gramatical na Substituição |
|---|---|---|
| **Adição** (Coord.) | *e, nem, não só... mas também, bem como, ademais* | *Bem como* e *não só... mas também* ligam ideias de mesma orientação |
| **Adversidade / Oposição** (Coord.) | *mas, porém, contudo, todavia, entretanto, no entanto, não obstante* | ***Mas*** só vai no início da oração; *porém/contudo/entretanto/todavia* podem ser deslocados entre vírgulas; pedem **Indicativo** |
| **Alternância** (Coord.) | *ou, ou... ou, ora... ora, quer... quer, seja... seja* | Podem indicar exclusão ou alternância de fatos |
| **Conclusão** (Coord.) | *logo, portanto, por conseguinte, assim, destarte, desse modo, **pois** (posposto ao verbo)* | ***Pois*** entre vírgulas **depois do verbo** = conclusivo (*"Estudou; será, **pois**, aprovado"*) |
| **Explicação** (Coord.) | *que, porque, porquanto, **pois** (anteposto ao verbo)* | Frequente após imperativo ou hipótese (*"Corra, **pois** o portão fechará"*) |
| **Causa** (Sub. Adv.) | *porque, já que, visto que, uma vez que, como (anteposta), **na medida em que**, **porquanto*** | ***Na medida em que*** = causa; ***Porquanto*** = causa/explicação! |
| **Concessão** (Sub. Adv.) | *embora, ainda que, mesmo que, **conquanto**, posto que, apesar de que, se bem que, malgrado* | Exigem verbo no **Subjuntivo**! ***Conquanto*** = *embora* (concessiva!) |
| **Condição** (Sub. Adv.) | *se, caso, **contanto que**, desde que, a menos que, salvo se, a não ser que* | ***Contanto que*** = condição (não confunda com *conquanto*!) |
| **Conformidade** (Sub. Adv.) | *conforme, segundo, como, consoante* | Exprime acordo/modelo (*"**Consoante** o edital..."*) |
| **Consequência** (Sub. Adv.) | *(tão/tanto/tal/tamanho) ... que, de modo que, de sorte que* | A causa está na principal e o efeito na subordinada |
| **Finalidade** (Sub. Adv.) | *para que, a fim de que, que (= para que)* | Sempre indica objetivo/propósito; usa **Subjuntivo** |
| **Proporção** (Sub. Adv.) | ***à medida que***, *à proporção que, quanto mais... (tanto) mais* | **NÃO existem** *"à medida em que"* nem *"na medida que"*! |
| **Tempo** (Sub. Adv.) | *quando, enquanto, assim que, logo que, mal, apenas, desde que (temporal), antes que* | *Mal* (= logo que): *"**Mal** saiu o gabarito, conferimos."* |

### Orações Adjetivas e Pronomes Relativos
- **Adjetiva Restritiva (SEM vírgula):** restringe o referente a um subconjunto (*"Os alunos que estudaram passaram"* = apenas os que estudaram).
- **Adjetiva Explicativa (COM vírgulas):** atribui qualidade a **todos** os elementos do referente (*"Os alunos, que estudaram, passaram"* = todos estudaram).
- **Pronomes Relativos Críticos:**
  - **`cujo / cuja / cujos / cujas`:** indica **posse**, concorda com o substantivo seguinte e **JAMAIS admite artigo depois de si** (*"o edital **cujas normas**..."* — nunca *"cujas as normas"*!).
  - **`onde`:** exclusivamente para **lugar físico/estático** (= *em que*). Com verbos de movimento que regem `a` (*ir, chegar, dirigir-se*), use **`aonde`** (*"o campus **aonde** vamos"*). Para tempo, situação ou ideia abstrata, use **`em que / no qual`** (*"a etapa **em que**..."*, nunca *"a etapa onde"*!).""",
                "fundatec_trap": "Trio mortal de confusão na FUNDATEC: **`conquanto`** = concessiva (= *embora*), **`contanto que`** = condicional (= *desde que*), **`porquanto`** = causal/explicativa (= *visto que / pois*). Além disso, ao trocar adversativa (*mas/porém*, com Indicativo) por concessiva (*embora/conquanto*, com Subjuntivo), verifique se o verbo da oração foi ajustado — sem o ajuste, há erro gramatical!",
            },
            {
                "id": "pt04-s3",
                "heading": "3. Regência Verbal e Nominal (Celso Pedro Luft) e Emprego da Crase",
                "body_md": """### Regência Verbal — Verbos Clássicos de Celso Pedro Luft

| Verbo | Sentido | Regência Normativa | Exemplo Correto |
|---|---|---|---|
| **Assistir** | Ver / presenciar | **VTI (`a`)** — não admite *lhe* → *a ele/ela* | *"O técnico **assistiu ao** treinamento / assistiu **a ele**."* |
| **Assistir** | Ajudar / prestar assistência | **VTD** (ou VTI, segundo Luft) | *"A equipe médica **assistiu o** paciente."* |
| **Assistir** | Caber / pertencer (direito) | **VTI (`a`)** — admite *lhe* | *"Esse direito **assiste ao** servidor / **assiste-lhe**."* |
| **Visar** | Almejar / objetivar | **VTI (`a`)** — não admite *lhe* → *a ele* | *"O projeto **visa à** modernização do portal."* |
| **Visar** | Mirar / dar visto | **VTD** | *"O diretor **visou o** documento."* |
| **Aspirar** | Desejar / almejar | **VTI (`a`)** — não admite *lhe* | *"Os candidatos **aspiram ao** cargo."* |
| **Aspirar** | Inalar / sorver | **VTD** | *"Aspirou o ar puro da serra."* |
| **Implicar** | Acarretar / resultar em | **VTD** (sem preposição *em*!) | *"A reforma **implica** economia de recursos."* |
| **Preferir** | Escolher antes | **VTDI (`algo A algo`)** — **NUNCA** *do que* nem *mais*! | *"**Prefiro** Python **a** Java."* |
| **Obedecer / Desobedecer** | Cumprir / violar | **VTI (`a`)** | *"Todos **obedeceram às** regras do edital."* |
| **Pagar / Perdoar** | Quitar / absolver | **Coisa = VTD**; **Pessoa = VTI (`a`)** | *"**Pagou** o boleto **ao** banco."* |
| **Lembrar / Esquecer** | Recordar / olvidar | **Sem pronome = VTD**; **Com pronome = VTI (`de`)** | *"**Esqueci** o prazo."* / *"**Esqueci-me do** prazo."* |
| **Chegar / Ir** | Deslocar-se | **VI (`a`)** — não use *em*! | *"**Chegamos ao** campus às 8h."* |
| **Simpatizar / Antipatizar** | Ter afinidade/aversão | **VTI (`com`)** — **NÃO** são pronominais! | *"**Simpatizei com** a proposta."* (jamais *"simpatizei-me"*) |
| **Informar / Avisar / Notificar** | Comunicar | Alguém (`OD`) **de** algo (`OI`) OU algo (`OD`) **a** alguém (`OI`) | *"**Informou** os alunos **da** data."* / *"**Informou** a data **aos** alunos."* |

- **Regência Nominal essencial:** *acessível **a**, adequado **a**, alheio **a**, análogo **a**, apto **a/para**, aversão **a/por**, compatível **com**, favorável **a**, imune **a/de**, passível **de**, preferível **a**, residente **em**, situado **em**.*

### Emprego do Acento Indicativo de Crase (`a` prep. + `a/as` art. ou pron. demonstrativo)
- **Casos OBRIGATÓRIOS:**
  1. Antes de substantivo feminino determinado por artigo (*"referiu-se **à** norma"* — teste: troque por masculino; se virar **`ao`**, há crase!).
  2. Locuções adverbiais, prepositivas e conjuntivas femininas (*às vezes, à noite, à vista, às pressas, à medida que, à disposição, à frente de, à procura de*).
  3. Horas determinadas (*"A prova inicia **às** 8h"*; *"das 8h **às** 11h30"* — mas **sem crase** após preposições *desde, após, para, entre*: *"desde as 8h"*).
  4. Antes de *aquele(s), aquela(s), aquilo* quando o termo regente exige `a` (*"Refiro-me **àquele** edital"*).
  5. Locução subentendida *à moda de* (*"bife **à** milanesa"*).
- **Casos PROIBIDOS (memorize sem hesitar!):**
  1. Antes de palavra **masculina** (*a prazo, a pé, a cavalo*).
  2. Antes de **verbo** (*a partir de, disposto a colaborar*).
  3. **`a` no singular antes de palavra feminina no plural** (*"referiu-se **a** normas"*, sem artigo — com artigo vai ao plural: *"referiu-se **às** normas"*).
  4. Entre **palavras repetidas** (*dia a dia, face a face, frente a frente*).
  5. Antes de **pronomes pessoais, indefinidos, demonstrativos e de tratamento** (*a ela, a qualquer servidor, a esta diretoria, a Vossa Senhoria* — exceções: *à senhora, à senhorita, à dona, à mesma, à própria, à qual*).
  6. Antes de **`casa`** (próprio lar) e **`terra`** (oposto a bordo) **sem especificador** (*"Voltei **a** casa"* vs. *"Voltei **à** casa dos meus pais"*).
- **Casos FACULTATIVOS (mnemônico `PNAté`):**
  1. Antes de **P**ronome possessivo feminino singular (*"Enviei **a / à** minha chefe"*).
  2. Antes de **N**ome próprio feminino (*"Entreguei **a / à** Marina"*).
  3. Após a preposição **Até** (*"Caminhei **até a / até à** biblioteca"*).
- **Nomes de lugares (topônimos):** *"Vou a, volto **da** → crase há! Vou a, volto **de** → crase pra quê?"* (*"Vou **à** Bahia"* / volto **da**; *"Vou **a** Santa Maria"* / volto **de** — mas com qualificador TEM crase: *"Vou **à** acolhedora Santa Maria"*).""",
                "fundatec_trap": "Os 4 alvos prediletos da FUNDATEC em crase/regência: (1) *à partir de* (PROIBIDO antes de verbo!); (2) *referiu-se à situações* (`a` singular + plural = PROIBIDO!); (3) *de segunda à sexta* (sem artigo no `de`, não há crase no `a`: correto **de segunda a sexta**; só **da segunda à sexta**); (4) *implicar em* e *preferir mais X do que Y* (reprovados na norma culta).",
            },
            {
                "id": "pt04-s4",
                "heading": "4. Concordância Verbal e Nominal + Colocação Pronominal (Bechara / Cegalla)",
                "body_md": """### Concordância Verbal — Regras de Ouro
1. **`Haver` (existir/ocorrer/tempo) e `Fazer` (tempo/clima):** são **impessoais** → sempre na **3ª pessoa do singular**, e **transmitem impessoalidade ao verbo auxiliar** da locução (*"**Deve haver** mudanças"*, *"**Vai fazer** três anos"*). Já **`existir`, `ocorrer` e `acontecer`** são **pessoais** e concordam normalmente (*"**Devem existir** mudanças"*).
2. **`SE` Apassivador vs. Índice de Indeterminação:** VTD/VTDI + `se` → verbo concorda com sujeito paciente (*"**Aprovaram-se** os pareceres"*); VTI/VI/VL + `se` → verbo preso no singular (*"**Trata-se** de pareceres técnicos"*).
3. **Expressões partitivas (*a maioria de, grande parte de, metade de*) + plural:** singular ou plural (*"A maioria dos inscritos **compareceu / compareceram**"*).
4. **Porcentagens:** concorda com o numeral ou com o especificador (*"1% dos servidores **faltou / faltaram**"*); havendo artigo/determinante antes do número, concorda com ele (*"**Os** 25% da verba **foram** aplicados"*).
5. **`Mais de um`:** verbo no **singular** (*"Mais de um candidato **gabaritou**"*), exceto com reciprocidade (*"Mais de um colega se abraçaram"*) ou repetição (*"Mais de um aluno, mais de um professor protestaram"*).
6. **Relativos `QUE` vs. `QUEM`:** com **`que`**, concorda com o antecedente (*"Fui **eu que fiz**"*); com **`quem`**, 3ª pessoa do singular (preferencial) ou antecedente (*"Fui eu **quem fez / fiz**"*).
7. **Sujeito composto posposto:** concorda com o núcleo mais próximo ou vai ao plural (*"**Chegou / Chegaram** o reitor e os pró-reitores"*).

### Concordância Nominal — Casos Críticos
- **`Anexo, incluso, obrigado, mesmo, próprio, quite`:** **VARIAM** com o referente (*"Seguem **anexas** as listas"*; *"Estamos **quites**"*). Atenção: a locução **`em anexo`** é **invariável**!
- **`É proibido / É necessário / É bom / É permitido`:** **sem** artigo/determinante = invariável (*"É **proibido** entrada"*); **com** artigo/determinante = concorda (*"É **proibida a** entrada"*).
- **`Menos`, `Alerta` (advérbio) e `Pseudo`:** **SEMPRE invariáveis** (*"**menos** etapas"*, *"Os fiscais permaneceram **alerta**"*).
- **`Só`:** adjetivo (= *sozinho*) varia (*"Eles ficaram **sós**"*); advérbio (= *somente*) é invariável (*"**Só** eles compareceram"*).

### Colocação Pronominal (Próclise, Mesóclise e Ênclise)
- **Próclise OBRIGATÓRIA (palavras atrativas):**
  1. **Palavras negativas:** *não, nunca, jamais, nada, ninguém, nem* (*"Não **se** exige experiência"*).
  2. **Advérbios SEM vírgula:** *sempre, já, talvez, aqui, hoje, também* (*"Sempre **nos** ajudam"*). **ATENÇÃO:** se houver **vírgula** após o advérbio, perde-se a atração e usa-se **ênclise** (*"Atualmente, **adota-se**..."*)!
  3. **Pronomes relativos, indefinidos e demonstrativos:** *que, onde, quem, cujo, tudo, todos, alguém, isso, aquilo* (*"Tudo **se** resolveu"*).
  4. **Conjunções subordinativas:** *quando, se, embora, porque, conforme, assim que, que* (*"Assim que **nos** enviarem..."*).
  5. **Frases interrogativas, exclamativas e optativas:** *"Quem **te** avisou?"*, *"Bons ventos **o** levem!"*.
  6. **`Em` + gerúndio:** *"Em **se** tratando de segurança..."*.
- **Ênclise OBRIGATÓRIA:** início absoluto de frase (*"**Entregou-se** o laudo"*, jamais *"Se entregou"*!), após pausa/vírgula e no imperativo afirmativo (*"**Envie-nos** o arquivo"*).
- **Mesóclise:** com verbo no **Futuro do Presente** ou **Futuro do Pretérito** quando **NÃO** há fator de próclise (*"**Realizar-se-á** o concurso"*, *"**Dir-lhe-ia** tudo"*). Havendo atração, a próclise prevalece (*"Não **se** realizará"*).
- **Proibições absolutas:** **NUNCA** ênclise em verbo no futuro (*"realizará-se"*, incorreto) e **NUNCA** ênclise após particípio (*"tinha enviado-me"*, incorreto → correto: *"tinha-me enviado"* ou *"tinha me enviado"*).""",
                "fundatec_trap": "A FUNDATEC ama combinar duas armadilhas numa só questão: (1) *'Devem haver novos editais'* (ERRO: *haver* impessoal força **Deve haver**); (2) *'Atualmente, se adota o sistema'* (ERRO: a vírgula após o advérbio bloqueia a próclise, exigindo **Atualmente, adota-se**!).",
            },
            {
                "id": "pt04-s5",
                "heading": "5. Pontuação: Vírgula, Ponto e Vírgula, Dois-Pontos, Travessão e Sentido",
                "body_md": """A pontuação moderna (Bechara, Cegalla, Cunha & Cintra) é guiada pela **sintaxe**, e não pela respiração do leitor.

### A Regra Proibitiva Fundamental (Ordem Direta S – V – C)
**NUNCA** separe por **uma única vírgula**:
- **Sujeito** do **Verbo** (*"Os candidatos aprovados na primeira fase**,** entregaram os títulos"* — incorreto);
- **Verbo** do **Objeto Direto ou Indireto** (*"A comissão analisou**,** todos os recursos"* — incorreto);
- **Nome** do **Complemento Nominal** ou **Adjunto Adnominal**.
*(Atenção: pode haver **duas vírgulas** entre sujeito e verbo apenas para isolar um termo **intercalado** — como aposto, adjunto adverbial ou oração explicativa!)*

### Casos Obrigatórios e Especiais da Vírgula
1. **Adjunto adverbial deslocado:** obrigatória se de longa extensão (3+ palavras: *"No último domingo de janeiro**,** ocorrerá a prova"*); facultativa se curto (1–2 palavras: *"Ontem(,) fizemos um simulado"*).
2. **Aposto explicativo, vocativo e expressões retificativas/explicativas** (*isto é, ou seja, aliás, por exemplo, a saber*).
3. **Enumeração** (termos coordenados sem conjunção) e **zeugma** (elipse verbal: *"O edital exige Python; o módulo 2**,** SQL"*).
4. **Oração subordinada adverbial anteposta ou intercalada:** *"Embora houvesse dúvidas**,** o prazo foi mantido."* (Quando posposta à principal, a vírgula é geralmente facultativa, salvo ênfase ou longa extensão.)
5. **Oração subordinada adjetiva explicativa:** exige vírgulas e **altera o sentido** se elas forem retiradas (passa a restritiva!).
6. **Antes de conjunções coordenativas** (*mas, porém, logo, pois*) e isolando conjunções deslocadas (*"O resultado**,** porém**,** saiu cedo"*).
7. **Antes da conjunção `E`:** usa-se vírgula quando: (a) há **sujeitos diferentes** (*"O professor explicou**,** e os alunos anotaram"*); (b) o `e` tem valor **adversativo** (= *mas*: *"Treinou meses**,** e desistiu na véspera"*); (c) há **polissíndeto** (repetição enfática).

### Outros Sinais de Pontuação Cobrados
- **Ponto e vírgula (`;`):** separa itens de enumeração/incisos legais, orações coordenadas longas que já contêm vírgulas internas ou antecede conjunções adversativas/conclusivas deslocadas.
- **Dois-pontos (`:`):** introduzem explicação/esclarecimento, enumeração, síntese ou citação direta.
- **Travessão (`—`) e Parênteses `()`:** podem substituir a **dupla vírgula** no isolamento de apostos explicativos ou intercalações. O travessão confere **ênfase**; os parênteses marcam informação **acessória/lateral**. Se o trecho estiver no meio da frase, é obrigatório **abrir e fechar** o par!""",
                "fundatec_trap": "Duas questões clássicas da FUNDATEC: (1) propor retirar **apenas uma** das vírgulas de um termo intercalado entre sujeito e verbo — isso SEMPRE gera erro sintático grave; (2) afirmar que retirar as vírgulas de uma oração adjetiva explicativa 'mantém o sentido original' — FALSO! Mantém a correção gramatical, mas **altera o sentido** (de todos para apenas parte do conjunto).",
            },
        ],
        "quick_review": [
            "CN vs. AA: ligado a adjetivo/advérbio = sempre CN; ligado a subst. concreto = sempre AA; ligado a subst. abstrato: agente = AA, paciente/alvo = CN.",
            "Conjunções campeãs de pegadinha: conquanto = embora (concessiva); contanto que = desde que (condicional); porquanto = visto que/pois (causal/explicativa); na medida em que = causa; à medida que = proporção.",
            "Pronomes relativos: nunca use artigo após 'cujo' ('cujas normas'); 'onde' só para lugar físico estático; 'aonde' com verbo que rege 'a'; para ideias/tempo use 'em que'.",
            "Regência (Luft): assistir a (ver), visar a (objetivar), aspirar a (desejar), obedecer a, preferir X a Y (sem 'do que' nem 'mais'), implicar algo (VTD, sem 'em'), esquecer algo / esquecer-se de algo.",
            "Crase: proibida antes de masculino, verbo ('a partir de'), 'a' singular + plural, palavras repetidas e indefinidos; facultativa no trio PNAté (possessivo fem. sing., nome próprio fem., após 'até').",
            "Concordância: haver/fazer impessoais transmitem singular ao auxiliar ('Deve haver soluções', 'Vai fazer dois anos'); existir/ocorrer variam; 'anexas' varia, 'em anexo' é invariável; 'é proibida a entrada' vs. 'é proibido entrada'.",
            "Colocação pronominal: vírgula após advérbio exige ênclise ('Atualmente, adota-se'); futuro sem atração exige mesóclise ('Realizar-se-á'); nunca ênclise em futuro ou particípio.",
            "Pontuação: nunca separar sujeito-verbo ou verbo-objeto por vírgula única; retirar vírgulas de oração adjetiva explicativa preserva a gramática, mas MUDA o sentido (vira restritiva).",
        ],
    },
]
