"""Apostilas completas de Legislação — Concurso IFFar Edital nº 406/2026 (Banca FUNDATEC).

Cobre 100% dos 11 normativos previstos no Anexo IX (p. 62) do Edital nº 406/2026:
1. Constituição Federal de 1988 (Arts. 1º ao 9º; Arts. 37 a 41; Arts. 205 a 214)
2. Lei nº 8.112/1990 (Regime Jurídico Único dos Servidores Públicos Federais)
3. Lei nº 11.892/2008 (Rede Federal e Institutos Federais)
4. Lei nº 11.091/2005 (PCCTAE — atualizada pelas Leis nº 14.695/2023 e nº 15.141/2025)
5. Decreto nº 1.171/1994 (Código de Ética Profissional do Servidor Público Federal)
6. Lei nº 8.429/1992 (Improbidade Administrativa — atualizada pela Lei nº 14.230/2021)
7. Lei nº 14.540/2023 (Programa de Prevenção e Enfrentamento ao Assédio Sexual)
8. Lei nº 9.784/1999 (Processo Administrativo Federal)
9. Lei nº 9.394/1996 (Lei de Diretrizes e Bases da Educação Nacional — LDB)
10. PDI IFFar 2019–2026 (Plano de Desenvolvimento Institucional)
11. Regimento Geral do IFFar (Resolução CONSUP nº 022/2016)
"""

from __future__ import annotations

APOSTILAS_LEGISLACAO = [
    # =========================================================================
    # MÓDULO LEG-01 — CONSTITUIÇÃO FEDERAL DE 1988
    # =========================================================================
    {
        "id": "leg-01",
        "discipline": "legislacao",
        "discipline_label": "Legislação",
        "order": 1,
        "title": "Constituição Federal de 1988: Princípios, Direitos, Administração Pública e Educação",
        "subtitle": "Arts. 1º ao 9º, Arts. 37 a 41 e Arts. 205 a 214 da CF/88 com foco na literalidade cobrada pela FUNDATEC.",
        "priority": "Alta",
        "estimated_minutes": 45,
        "edital_items": [
            "Constituição da República Federativa do Brasil de 1988 — Arts. 1º ao 9º (Princípios Fundamentais e Direitos e Garantias Fundamentais)",
            "Constituição da República Federativa do Brasil de 1988 — Arts. 37 a 41 (Da Administração Pública e dos Servidores Públicos)",
            "Constituição da República Federativa do Brasil de 1988 — Arts. 205 a 214 (Da Educação)",
        ],
        "sections": [
            {
                "id": "cf-principios-fundamentais",
                "heading": "1. Princípios Fundamentais (Arts. 1º a 4º)",
                "body_md": """A FUNDATEC costuma iniciar provas de Legislação cobrando a distinção exata entre **Fundamentos (art. 1º)**, **Objetivos Fundamentais (art. 3º)** e **Princípios das Relações Internacionais (art. 4º)** da República Federativa do Brasil.

### Quadro Comparativo de Ouro (Arts. 1º, 3º e 4º)

| Dispositivo | Categoria | Mnemônico / Palavras-Chave | Incisos Literais (CF/88) |
|---|---|---|---|
| **Art. 1º** | **Fundamentos** da República | **So-Ci-Di-Va-Plu** (substantivos) | I — **So**berania; II — **Ci**dadania; III — **Di**gnidade da pessoa humana; IV — **Va**lores sociais do trabalho e da livre iniciativa; V — **Plu**ralismo político. |
| **Art. 3º** | **Objetivos** Fundamentais | **Con-Ga-Er-Pro** (verbos no infinitivo!) | I — **Con**struir uma sociedade livre, justa e solidária; II — **Ga**rantir o desenvolvimento nacional; III — **Er**radicar a pobreza e a marginalização e reduzir as desigualdades sociais e regionais; IV — **Pro**mover o bem de todos, sem preconceitos de origem, raça, sexo, cor, idade e quaisquer outras formas de discriminação. |
| **Art. 4º** | **Relações Internacionais** | **AINDA NÃO COMPREI RECO** | Independência nacional; prevalência dos direitos humanos; autodeterminação dos povos; não-intervenção; igualdade entre os Estados; defesa da paz; solução pacífica dos conflitos; repúdio ao terrorismo e ao racismo; cooperação entre os povos para o progresso da humanidade; concessão de asilo político. |

### Pontos Complementares Indispensáveis
- **Forma de Governo:** República. **Forma de Estado:** Federação (união indissolúvel dos Estados, Municípios e do DF — art. 1º, *caput*).
- **Soberania popular (art. 1º, parágrafo único):** *"Todo o poder emana do povo, que o exerce por meio de representantes eleitos ou diretamente, nos termos desta Constituição."* (Democracia semidireta ou participativa).
- **Separação dos Poderes (art. 2º):** São Poderes da União, **independentes e harmônicos entre si**, o Legislativo, o Executivo e o Judiciário.
- **Integração Latino-Americana (art. 4º, parágrafo único):** A República Federativa do Brasil buscará a integração econômica, política, social e cultural dos povos da **América Latina**, visando à formação de uma comunidade latino-americana de nações.""",
                "fundatec_trap": "A FUNDATEC adora misturar incisos do art. 1º (Fundamentos), art. 3º (Objetivos) e art. 4º (Relações Internacionais). Regra infalível: os OBJETIVOS (art. 3º) sempre começam com verbos no infinitivo (construir, garantir, erradicar, promover). Atenção também: 'reduzir a pobreza' é errado — o texto diz ERRADICAR a pobreza e a marginalização e REDUZIR as desigualdades sociais e regionais!",
            },
            {
                "id": "cf-direitos-garantias-sociais",
                "heading": "2. Direitos e Garantias Fundamentais e Direitos Sociais (Arts. 5º ao 9º)",
                "body_md": """O **art. 5º** consagra a igualdade perante a lei e garante aos brasileiros e aos **estrangeiros residentes no País** a inviolabilidade do direito à vida, à liberdade, à igualdade, à segurança e à propriedade (o STF estende direitos fundamentais também a estrangeiros em trânsito).

### Incisos de Alta Incidência no Art. 5º
- **Legalidade (inc. II):** Ninguém será obrigado a fazer ou deixar de fazer alguma coisa senão em virtude de **lei**.
- **Inviolabilidade do domicílio (inc. XI):** A casa é asilo inviolável, ninguém nela podendo penetrar sem consentimento do morador, salvo: em caso de **flagrante delito** ou **desastre**, ou para **prestar socorro** (a qualquer hora), ou, **durante o dia**, por determinação **judicial**.
- **Sigilo de comunicações (inc. XII):** É inviolável o sigilo da correspondência e das comunicações telegráficas, de dados e das comunicações telefônicas, salvo, no **último caso** (comunicações telefônicas), por ordem judicial, para fins de **investigação criminal ou instrução processual penal**.
- **Liberdade de reunião (inc. XVI):** Todos podem reunir-se pacificamente, sem armas, em locais abertos ao público, **independentemente de autorização**, desde que não frustrem outra reunião anteriormente convocada para o mesmo local, sendo apenas exigido **prévio aviso** à autoridade competente.
- **Associações (incs. XVII a XXI):** Plena liberdade para fins lícitos, vedada a de caráter paramilitar; criação independe de autorização; dissolução compulsória exige **decisão judicial transitada em julgado**, enquanto a suspensão das atividades exige **decisão judicial** (não precisa de trânsito em julgado!).
- **Informação, Petição, Processo e Dados Pessoais (incs. XXXIII, XXXIV, LV, LXXVIII e LXXIX):** Todos têm direito a receber informações de órgãos públicos (salvo sigilo imprescindível à segurança da sociedade/Estado); direito de petição e certidões **independentemente do pagamento de taxas**; garantidos o **contraditório e a ampla defesa** em processo judicial ou administrativo e a **razoável duração do processo**; e assegurado o direito fundamental à **proteção dos dados pessoais, inclusive nos meios digitais** (inc. LXXIX — **EC nº 115/2022**, muito relevante para cargos de TI!).
- **Regime de Crimes Especiais (incs. XLII a XLIV):**
  - **Inafiançáveis e IMPRESCRITÍVEIS:** **Ra**cismo (XLII) e **Ação** de grupos armados contra a ordem constitucional e o Estado Democrático (XLIV) — mnemônico **RAÇÃO**.
  - **Inafiançáveis e INSUSCETÍVEIS de graça ou anistia:** **3TH** — **T**ortura, **T**ráfico ilícito de entorpecentes, **T**errorismo e crimes **H**ediondos (XLIII).
- **Tratados de Direitos Humanos (art. 5º, § 3º):** Equivalem às **emendas constitucionais** quando aprovados, em cada Casa do Congresso Nacional, em **2 turnos**, por **3/5** dos votos dos respectivos membros.

### Remédios Constitucionais (Art. 5º, LXVIII a LXXIII)

| Remédio | Finalidade | Custas / Observação |
|---|---|---|
| **Habeas Corpus (LXVIII)** | Proteger a liberdade de locomoção (ir e vir). | Gratuito (inc. LXXVII). |
| **Habeas Data (LXXII)** | Assegurar conhecimento ou retificação de informações relativas à pessoa do impetrante em bancos de dados públicos ou de caráter público. | Gratuito (inc. LXXVII). |
| **Mandado de Segurança (LXIX/LXX)** | Proteger direito **líquido e certo** não amparado por HC ou HD. Coletivo: partido político com representação no CN; organização sindical, entidade de classe ou associação legalmente constituída e em funcionamento há pelo menos **1 ano**. | Não é gratuito em regra. |
| **Mandado de Injunção (LXXI)** | Suprir falta de norma regulamentadora que torne inviável o exercício de direitos/liberdades constitucionais e prerrogativas de nacionalidade, soberania e cidadania. | — |
| **Ação Popular (LXXIII)** | Proposta por qualquer **cidadão** (eleitor em dia) para anular ato lesivo ao patrimônio público, moralidade administrativa, meio ambiente e patrimônio histórico/cultural. | Autor isento de custas e sucumbência, **salvo comprovada má-fé**. |

### Direitos Sociais, Trabalhistas, Sindicais e Greve (Arts. 6º ao 9º)
- **Art. 6º (Direitos Sociais):** **E**ducação, **S**aúde, **A**limentação, **T**rabalho, **M**oradia, **T**ransporte, **L**azer, **S**egurança, **P**revidência social, **P**roteção à maternidade e à infância e **A**ssistência aos desamparados. *(Parágrafo único — EC 114/2021: todo brasileiro em situação de vulnerabilidade social terá direito a uma renda básica familiar).*
- **Art. 7º (Trabalhadores urbanos e rurais):** Jornada normal ≤ **8h diárias e 44h semanais** (inc. XIII); adicional noturno; repouso semanal remunerado preferencialmente aos domingos; férias anuais remuneradas com pelo menos **1/3 a mais**; licença à gestante de **120 dias**; aviso prévio mínimo de **30 dias**; prescrição trabalhista de **5 anos**, até o limite de **2 anos** após a extinção do contrato (inc. XXIX); proibição de trabalho noturno, perigoso ou insalubre a **menores de 18 anos** e de qualquer trabalho a **menores de 16 anos**, salvo na condição de **aprendiz, a partir de 14 anos** (inc. XXXIII).
- **Art. 8º (Associação Sindical):** Livre associação; vedada exigência de autorização estatal (ressalvado registro no órgão competente); **unicidade sindical** (vedada criação de mais de uma organização sindical representativa de categoria na mesma base territorial, não inferior à área de um **Município**); ninguém será obrigado a filiar-se ou manter-se filiado (inc. V); estabilidade do dirigente sindical a partir do registro da candidatura até **1 ano** após o final do mandato, salvo falta grave (inc. VIII).
- **Art. 9º (Direito de Greve):** É assegurado o direito de greve, competindo aos trabalhadores decidir sobre a oportunidade de exercê-lo e sobre os interesses que devam por meio dele defender. Serviços ou atividades essenciais são definidos em lei.""",
                "fundatec_trap": "Três armadilhas recorrentes: (1) dizer que a dissolução compulsória de associação exige apenas decisão judicial simples — ERRADO, a dissolução exige TRÂNSITO EM JULGADO, enquanto a suspensão exige apenas decisão judicial (art. 5º, XIX); (2) trocar 'prévio aviso' por 'prévia autorização' no direito de reunião (inc. XVI); (3) na idade do aprendiz, trocar 14/16/18 anos (art. 7º, XXXIII).",
            },
            {
                "id": "cf-administracao-publica",
                "heading": "3. Administração Pública (Arts. 37 e 38)",
                "body_md": """O **art. 37** rege a Administração Pública direta e indireta de qualquer dos Poderes da União, dos Estados, do Distrito Federal e dos Municípios.

### Princípios Constitucionais Expressos — LIMPE (Art. 37, *caput*)
1. **L**egalidade: o agente público só pode fazer o que a lei determina ou autoriza.
2. **I**mpessoalidade: vedação à promoção pessoal (art. 37, § 1º — publicidade educativa/informativa sem nomes, símbolos ou imagens que caracterizem promoção pessoal) e isonomia.
3. **M**oralidade: probidade, boa-fé e decoro administrativo.
4. **P**ublicidade: transparência dos atos oficiais como regra.
5. **E**ficiência (incluído pela EC nº 19/1998): economicidade, celeridade e resultados com qualidade.

### Regras Constitucionais de Acesso, Concursos, Acumulação e Responsabilidade
- **Cargos, empregos e funções (art. 37, I e II):** Acessíveis aos brasileiros que preencham os requisitos legais, assim como aos **estrangeiros, na forma da lei**. A investidura em cargo ou emprego público depende de **aprovação prévia em concurso público** de provas ou de provas e títulos, ressalvadas as nomeações para **cargo em comissão** declarado em lei de livre nomeação e exoneração.
- **Prazo de validade do concurso (art. 37, III):** **Até 2 anos**, prorrogável **uma vez, por igual período**.
- **Funções de confiança × Cargos em comissão (art. 37, V):**
  - **Funções de confiança:** exercidas **EXCLUSIVAMENTE** por servidores ocupantes de **cargo efetivo**.
  - **Cargos em comissão:** preenchidos por servidores de carreira nos casos, condições e percentuais mínimos previstos em lei.
  - **Ambos** destinam-se apenas às atribuições de **direção, chefia e assessoramento**.
- **Sindicalização e Greve dos Servidores (art. 37, VI e VII):** Garantido o direito à livre associação sindical; o direito de greve será exercido nos termos e limites definidos em **lei específica**.
- **Teto Remuneratório (art. 37, XI):** Nenhum subsídio ou remuneração pode exceder o subsídio mensal, em espécie, dos **Ministros do Supremo Tribunal Federal (STF)**.
- **Acumulação Remunerada de Cargos Públicos (art. 37, XVI e XVII):** É **vedada** como regra (a proibição estende-se a empregos e funções e abrange autarquias, fundações, empresas públicas, sociedades de economia mista e suas subsidiárias). **Exceções** (desde que haja **compatibilidade de horários** e observado o teto):
  - **a)** 2 cargos de **professor**;
  - **b)** 1 cargo de **professor** com outro **técnico ou científico**;
  - **c)** 2 cargos ou empregos privativos de **profissionais de saúde**, com profissões regulamentadas.
- **Criação de Entidades da Administração Indireta (art. 37, XIX):** Somente por **lei específica** poderá ser **criada autarquia** e **autorizada** a instituição de empresa pública, de sociedade de economia mista e de fundação (cabendo à lei complementar definir as áreas de atuação das fundações).
- **Responsabilidade Civil do Estado (art. 37, § 6º):** As pessoas jurídicas de direito público e as de direito privado prestadoras de serviços públicos responderão pelos danos que seus agentes, nessa qualidade, causarem a terceiros (**responsabilidade objetiva** — independe de dolo ou culpa do agente), assegurado o **direito de regresso** contra o responsável nos casos de **dolo ou culpa** (responsabilidade subjetiva do agente).

### Servidor Público em Mandato Eletivo (Art. 38)

| Mandato Eletivo | Situação do Cargo Efetivo | Remuneração |
|---|---|---|
| **Federal, Estadual ou Distrital** | **Afastado** do cargo, emprego ou função. | Percebe a do mandato eletivo. |
| **Prefeito** | **Afastado** do cargo, emprego ou função. | **Facultado optar** pela sua remuneração. |
| **Vereador (com compatibilidade de horários)** | **Permanece** no cargo (acumula). | Percebe as vantagens do cargo **sem prejuízo** da remuneração do cargo eletivo. |
| **Vereador (sem compatibilidade de horários)** | **Afastado** do cargo. | **Facultado optar** pela sua remuneração (mesma regra do Prefeito). |

*Obs.: Em qualquer caso de afastamento para mandato eletivo, o tempo de serviço conta para todos os efeitos legais, **exceto para promoção por merecimento** (art. 38, IV).*""",
                "fundatec_trap": "Clássico da FUNDATEC no art. 37: (1) inverter 'função de confiança' (EXCLUSIVA de servidor efetivo) com 'cargo em comissão' (percentual mínimo para carreira); (2) afirmar que o concurso tem validade fixa de 2 anos — o texto diz ATÉ 2 anos; (3) dizer que o servidor investido no mandato de Deputado Federal pode optar pela remuneração — ERRADO, a opção só existe para Prefeito e para Vereador sem compatibilidade de horários.",
            },
            {
                "id": "cf-servidores-estabilidade",
                "heading": "4. Dos Servidores Públicos: Regime, Estabilidade e Perda do Cargo (Arts. 39 a 41)",
                "body_md": """Os **arts. 39 a 41** consolidam as garantias funcionais do servidor público estatutário, tema diretamente ligado à vida funcional do Analista de TI do IFFar.

### Remuneração, Direitos Trabalhistas Aplicáveis e Previdência (Arts. 39 e 40)
- **Art. 39, § 3º:** Aplica-se aos servidores ocupantes de cargo público parte dos direitos do art. 7º, incluindo salário mínimo, 13º salário, adicional noturno, salário-família, jornada ≤ 8h/44h, repouso semanal remunerado, hora extra mínima de 50%, férias com acréscimo de **1/3**, licença à gestante e licença-paternidade, redução dos riscos do trabalho e proibição de discriminação. *(Atenção: servidores estatutários NÃO têm direito constitucional a FGTS nem aviso prévio!).*
- **Art. 39, § 4º:** O membro de Poder, o detentor de mandato eletivo, os Ministros de Estado e os Secretários Estaduais e Municipais são remunerados exclusivamente por **subsídio** fixado em **parcela única**.
- **Art. 40 (Regime Próprio de Previdência Social — RPPS):** Caráter **contributivo e solidário**; aposentadoria compulsória aos **70 anos** de idade, ou aos **75 anos**, na forma de lei complementar (LC nº 152/2015 já fixou em 75 anos!); aposentadoria voluntária na União exige idade mínima de **62 anos (mulher)** e **65 anos (homem)**, conforme EC nº 103/2019.

### Estabilidade e Hipóteses de Perda do Cargo (Art. 41)
- **Aquisição da estabilidade (art. 41, *caput* e § 4º):** São estáveis após **3 (três) anos de efetivo exercício** os servidores nomeados para cargo de provimento efetivo em virtude de **concurso público**. Como condição obrigatória para a aquisição da estabilidade, exige-se **avaliação especial de desempenho por comissão instituída para essa finalidade**.
- **Hipóteses constitucionais de perda do cargo pelo servidor estável (art. 41, § 1º + art. 169, § 4º):**
  1. Em virtude de **sentença judicial transitada em julgado** (art. 41, § 1º, I);
  2. Mediante **processo administrativo** em que lhe seja assegurada **ampla defesa** (art. 41, § 1º, II);
  3. Mediante procedimento de **avaliação periódica de desempenho**, na forma de **lei complementar**, assegurada ampla defesa (art. 41, § 1º, III);
  4. Para cumprimento de limites de despesas com pessoal (art. 169, § 4º — medida extrema após exoneração de comissionados e não estáveis).
- **Reintegração (art. 41, § 2º):** Invalidada por **sentença judicial** a demissão do servidor estável, será ele **reintegrado**, e o eventual ocupante da vaga, **se estável**, será **reconduzido** ao cargo de origem, **sem direito a indenização**, aproveitado em outro cargo ou posto em **disponibilidade** com remuneração proporcional ao tempo de serviço.
- **Extinção ou desnecessidade do cargo (art. 41, § 3º):** Extinto o cargo ou declarada a sua desnecessidade, o servidor **estável** ficará em **disponibilidade**, com remuneração **proporcional ao tempo de serviço**, até seu adequado aproveitamento em outro cargo.""",
                "fundatec_trap": "A FUNDATEC costuma colocar 'remuneração integral' na disponibilidade do art. 41, § 3º — ERRADO, é remuneração PROPORCIONAL ao tempo de serviço! Também cobra se o servidor reconduzido tem direito a indenização (art. 41, § 2º) — NÃO tem direito a indenização! E cuidado: avaliação periódica de desempenho do § 1º, III depende de LEI COMPLEMENTAR (não lei ordinária).",
            },
            {
                "id": "cf-educacao",
                "heading": "5. Da Educação na Constituição Federal (Arts. 205 a 214)",
                "body_md": """Os **arts. 205 a 214** formam o núcleo constitucional que legitima a existência dos Institutos Federais e são presença garantida em concursos de IFs organizados pela FUNDATEC.

### Conceito e Princípios do Ensino (Arts. 205 e 206)
- **Art. 205:** A educação, **direito de todos e dever do Estado e da família**, será promovida e incentivada com a colaboração da sociedade, visando ao **pleno desenvolvimento da pessoa**, seu **preparo para o exercício da cidadania** e sua **qualificação para o trabalho**.
- **Art. 206 (Princípios do Ensino):**
  - I — igualdade de condições para o acesso e permanência na escola;
  - II — liberdade de aprender, ensinar, pesquisar e divulgar o pensamento, a arte e o saber;
  - III — pluralismo de ideias e de concepções pedagógicas, e coexistência de instituições públicas e privadas de ensino;
  - IV — **gratuidade do ensino público em estabelecimentos oficiais**;
  - V — valorização dos profissionais da educação escolar, garantidos planos de carreira, com ingresso **exclusivamente por concurso público** de provas e títulos aos das redes públicas;
  - VI — **gestão democrática do ensino público**, na forma da lei;
  - VII — garantia de padrão de qualidade;
  - VIII — piso salarial profissional nacional para os profissionais da educação escolar pública;
  - IX — garantia do **direito à educação e à aprendizagem ao longo da vida** (incluído pela EC nº 108/2020).

### Autonomia Universitária, Dever do Estado e Financiamento (Arts. 207 a 214)

| Artigo | Regra Constitucional Essencial |
|---|---|
| **Art. 207** | As universidades gozam de autonomia **didático-científica, administrativa e de gestão financeira e patrimonial**, e obedecerão ao princípio de **indissociabilidade entre ensino, pesquisa e extensão**. (§ 1º: facultado admitir professores, técnicos e cientistas estrangeiros; § 2º: o disposto aplica-se às **instituições de pesquisa científica e tecnológica**). |
| **Art. 208** | Dever do Estado: **I** — educação básica **obrigatória e gratuita dos 4 aos 17 anos** (assegurada inclusive sua oferta gratuita para todos os que a ela não tiveram acesso na idade própria); **II** — progressiva universalização do ensino médio gratuito; **III** — atendimento educacional especializado aos portadores de deficiência, **preferencialmente na rede regular**; **IV** — educação infantil, em creche e pré-escola, às crianças **até 5 anos**; **§ 1º** — acesso ao ensino obrigatório e gratuito é **direito público subjetivo**; **§ 2º** — o não-oferecimento ou oferta irregular importa responsabilidade da autoridade competente. |
| **Art. 209** | O ensino é livre à iniciativa privada, atendidas **duas condições cumulativas**: I — cumprimento das normas gerais da educação nacional; II — autorização e avaliação de qualidade pelo Poder Público. |
| **Art. 210** | Fixação de conteúdos mínimos para o ensino fundamental. **§ 1º:** O **ensino religioso**, de **matrícula facultativa**, constituirá disciplina dos horários normais das escolas públicas de **ensino fundamental**. **§ 2º:** Ensino fundamental regular ministrado em língua portuguesa, assegurada às comunidades indígenas também a utilização de suas línguas maternas e processos próprios de aprendizagem. |
| **Art. 211** | Regime de colaboração entre União, Estados, DF e Municípios. **Municípios:** atuação prioritária no ensino fundamental e educação infantil. **Estados e DF:** atuação prioritária no ensino fundamental e médio. **União:** organiza o sistema federal e financia as instituições de ensino públicas federais (função redistributiva e supletiva). |
| **Art. 212** | Aplicação anual mínima da receita resultante de impostos na manutenção e desenvolvimento do ensino: **União — nunca menos de 18%**; **Estados, DF e Municípios — 25%, no mínimo**. *(Art. 212-A: FUNDEB de caráter permanente — EC 108/2020).* |
| **Art. 213** | Recursos públicos destinados às escolas públicas, podendo ser dirigidos a escolas **comunitárias, confessionais ou filantrópicas** sem fins lucrativos (desde que comprovem finalidade não lucrativa e destinação do patrimônio a outra escola similar ou ao Poder Público em caso de encerramento). |
| **Art. 214** | A lei estabelecerá o **Plano Nacional de Educação (PNE)**, de duração **decenal** (10 anos), com o objetivo de articular o sistema nacional de educação em regime de colaboração. |""",
                "fundatec_trap": "Atenção máxima a 4 números da Educação na CF/88 que a FUNDATEC troca sempre: (1) Educação básica obrigatória e gratuita: 4 aos 17 anos (não 6 aos 14!); (2) Creche e pré-escola: até 5 anos (não 6 anos!); (3) Percentuais mínimos de impostos: União 18% e Estados/DF/Municípios 25% (não inverta!); (4) PNE tem duração DECENAL (10 anos), não quinquenal! E o ensino religioso tem matrícula FACULTATIVA (mas oferta obrigatória pela escola pública de ensino fundamental).",
            },
        ],
        "quick_review": [
            "Art. 1º (Fundamentos = So-Ci-Di-Va-Plu) × Art. 3º (Objetivos = verbos Con-Ga-Er-Pro: construir, garantir, erradicar pobreza/reduzir desigualdades, promover) × Art. 4º (Relações Internacionais).",
            "Art. 5º: RAÇÃO (Racismo e Ação de grupos armados) = inafiançáveis e IMPRESCRITÍVEIS; 3TH (Tortura, Tráfico, Terrorismo, Hediondos) = inafiançáveis e insuscetíveis de graça/anistia.",
            "Art. 5º, § 3º: Tratados de direitos humanos com status de emenda constitucional exigem aprovação em 2 turnos por 3/5 em cada Casa do Congresso Nacional.",
            "Art. 37: LIMPE; concurso válido por ATÉ 2 anos (prorrogável 1x por igual período); função de confiança = EXCLUSIVA de servidor efetivo; cargo em comissão = direção, chefia e assessoramento.",
            "Art. 37, XVI (Acumulação permitida com compatibilidade de horários): 2 de professor; 1 professor + 1 técnico/científico; 2 privativos de profissionais de saúde regulamentados.",
            "Art. 37, § 6º: Responsabilidade civil do Estado é OBJETIVA; direito de regresso contra o agente é SUBJETIVO (exige dolo ou culpa).",
            "Art. 41: Estabilidade após 3 anos de efetivo exercício + avaliação especial por comissão; perda do cargo estável por sentença transitada em julgado, PAD com ampla defesa, avaliação periódica (LC) ou excesso de despesa (art. 169, § 4º).",
            "Arts. 205–214: Educação obrigatória 4–17 anos; infantil até 5 anos; União aplica ≥ 18% e Estados/DF/Municípios ≥ 25% de impostos; PNE decenal (10 anos); ensino religioso de matrícula facultativa.",
        ],
    },
    # =========================================================================
    # MÓDULO LEG-02 — LEI Nº 8.112/1990 (REGIME JURÍDICO ÚNICO)
    # =========================================================================
    {
        "id": "leg-02",
        "discipline": "legislacao",
        "discipline_label": "Legislação",
        "order": 2,
        "title": "Lei nº 8.112/1990: Regime Jurídico Único dos Servidores Públicos Federais",
        "subtitle": "Provimento, prazos de posse/exercício, estágio probatório, vacância, remoção/redistribuição, direitos, deveres, proibições, penalidades, prescrição e PAD.",
        "priority": "Alta",
        "estimated_minutes": 55,
        "edital_items": [
            "Lei nº 8.112, de 11 de dezembro de 1990 — Dispõe sobre o regime jurídico dos servidores públicos civis da União, das autarquias e das fundações públicas federais",
        ],
        "sections": [
            {
                "id": "rju-provimento-prazos-vacancia",
                "heading": "1. Provimento, Posse, Exercício, Estágio Probatório e Vacância",
                "body_md": """A **Lei nº 8.112/1990** é o estatuto que regerá o servidor técnico-administrativo do IFFar (autarquia federal). As questões da FUNDATEC sobre os primeiros títulos concentram-se em classificações e prazos exatos.

### Requisitos de Investidura (Art. 5º) e Reserva de Vagas
- Requisitos básicos: nacionalidade brasileira; gozo dos direitos políticos; quitação com as obrigações militares e eleitorais; nível de escolaridade exigido; **idade mínima de 18 anos**; aptidão física e mental.
- **Pessoas com Deficiência (art. 5º, § 2º):** Reservadas **até 20%** das vagas oferecidas no concurso.
- **Estrangeiros (art. 5º, § 3º):** Universidades e instituições de pesquisa científica e tecnológica federais podem prover cargos com professores, técnicos e cientistas estrangeiros.

### As 7 Formas de Provimento (Art. 8º) — Mnemônico: PAN + 4R
1. **Nomeação** *(única forma de provimento ORIGINÁRIO)*: em caráter efetivo ou em comissão (art. 9º).
2. **Promoção** *(também é forma de vacância!)*: elevação na carreira.
3. **Readaptação** *(art. 24 — também é forma de vacância!)*: investidura do servidor em cargo compatível com limitação física ou mental sofrida.
4. **Reversão** *(art. 25)*: retorno à atividade de servidor **aposentado** — por invalidez (junta médica declara insubsistentes os motivos) ou no interesse da Administração (aposentadoria voluntária nos **5 anos** anteriores à solicitação, se estável e houver cargo vago). **Não** pode reverter aposentado que já completou **70 anos** (art. 27).
5. **Aproveitamento** *(art. 30)*: retorno obrigatório à atividade de servidor em **disponibilidade** (em cargo de atribuições e vencimentos compatíveis).
6. **Reintegração** *(art. 28)*: reinvestidura do servidor **estável** no cargo anteriormente ocupado quando invalidada a sua **demissão** por decisão administrativa ou judicial, com ressarcimento de todas as vantagens.
7. **Recondução** *(art. 29)*: retorno do servidor **estável** ao cargo anteriormente ocupado em decorrência de: **I)** inabilitação em estágio probatório relativo a outro cargo; ou **II)** reintegração do anterior ocupante.

*(Atenção: **Transferência** e **Ascensão** foram **REVOGADAS** pela Lei nº 9.527/1997 e declaradas inconstitucionais!)*

### Tabela de Prazos Essenciais de Ingresso e Estágio Probatório

| Evento | Prazo Legal | Base Legal | Consequência se Descumprido |
|---|---|---|---|
| **Posse** (investidura no cargo) | **30 dias** contados da publicação do ato de provimento | Art. 13, § 1º | Ato de provimento tornado **sem efeito** (art. 13, § 6º). *Pode ocorrer por procuração específica (§ 3º).* |
| **Exercício** (efetivo desempenho) | **15 dias** contados da data da posse | Art. 15, § 1º | Servidor **exonerado de ofício** (art. 15, § 2º). |
| **Trânsito** (deslocamento para nova sede) | **Mínimo 10 e máximo 30 dias** | Art. 18 | Contado da publicação do ato (removido, redistribuído, requisitado, cedido ou em exercício provisório). |
| **Avaliação final do estágio probatório** | **4 meses antes** de findo o período | Art. 20, § 1º | Submetida à homologação da autoridade competente. |
| **Duração do Estágio Probatório** | **36 meses (3 anos)** *(jurisprudência STF/STJ alinhada à EC 19/98)* | Art. 20 × Art. 41 CF | **Atenção:** a letra histórica do art. 20 ainda traz "24 meses", mas o entendimento pacífico (STJ/STF/AGU) fixou em **3 anos** para coincidir com a estabilidade. |

- **Fatores avaliados no Estágio Probatório (art. 20, I–V) — Mnemônico RAPID:** **R**esponsabilidade, **A**ssiduidade, **P**rodutividade, capacidade de **I**niciativa e **D**isciplina.
- **Vacância (art. 33) — 7 hipóteses:** exoneração, demissão, promoção, readaptação, aposentadoria, posse em outro cargo inacumulável e falecimento. *(Exoneração NÃO tem caráter punitivo; demissão SIM!)*""",
                "fundatec_trap": "Duas pegadinhas fatais da FUNDATEC: (1) se o nomeado não toma posse em 30 dias, ele NÃO é exonerado nem demitido — o ato de provimento é TORNADO SEM EFEITO; já se toma posse e não entra em exercício em 15 dias, é EXONERADO de ofício! (2) Colocar 'transferência', 'ascensão' ou 'redistribuição' como formas de provimento do art. 8º — todas estão ERRADAS!",
            },
            {
                "id": "rju-remocao-redistribuicao-direitos",
                "heading": "2. Remoção, Redistribuição, Vantagens, Licenças e Concessões",
                "body_md": """### Remoção (Art. 36) × Redistribuição (Art. 37)

| Critério | Remoção (Art. 36) | Redistribuição (Art. 37) |
|---|---|---|
| **O que se desloca?** | O **SERVIDOR** (a pedido ou de ofício). | O **CARGO de provimento efetivo** (ocupado ou vago). |
| **Âmbito** | No âmbito do **mesmo quadro** (com ou sem mudança de sede). | Para **outro órgão ou entidade do mesmo Poder** (no âmbito do quadro geral de pessoal). |
| **Iniciativa / Interesse** | De ofício (interesse da Adm.); a pedido a critério da Adm.; ou **a pedido independentemente do interesse da Adm.** (3 hipóteses: acompanhar cônjuge/companheiro servidor deslocado no interesse da Adm.; motivo de saúde própria ou de dependente; processo seletivo interno). | **Sempre ex officio** (no interesse da Administração), observados equivalência de vencimentos, manutenção da essência das atribuições e compatibilidade de escolaridade. |

### Direitos, Vantagens, Férias, Licenças e Concessões
- **Vencimento × Remuneração (arts. 40 e 41):** Vencimento é a retribuição pecuniária pelo exercício do cargo, com valor fixado em lei; Remuneração é o **vencimento + vantagens pecuniárias permanentes**.
- **Vantagens (art. 49):**
  - **Indenizações** (ajuda de custo, diárias, transporte, auxílio-moradia): **NÃO se incorporam** ao vencimento ou provento para qualquer efeito (art. 49, § 1º).
  - **Gratificações e Adicionais** (retribuição por função, gratificação natalina, insalubridade/periculosidade/penosidade, serviço extraordinário +50%, adicional noturno +25% entre 22h e 5h com hora de 52min30s, adicional de férias +1/3): incorporam-se nos casos e condições indicados em lei (§ 2º).
- **Férias (art. 77):** 30 dias anuais, acumuláveis até o máximo de **2 períodos** no caso de necessidade do serviço; para o primeiro período aquisitivo exigem-se **12 meses** de exercício; podem ser parceladas em até **3 etapas** (desde que requeridas pelo servidor e no interesse da Administração).
- **Licenças (art. 81):**
  1. Por motivo de **doença em pessoa da família** (cônjuge/companheiro, pais, filhos, padrasto/madrasta, enteado ou dependente que viva às suas expensas — até **60 dias** com remuneração + até **90 dias** sem remuneração a cada 12 meses, art. 83, § 2º);
  2. Por motivo de **afastamento do cônjuge ou companheiro** (prazo indeterminado e **sem remuneração** — art. 84, § 1º);
  3. Para o **serviço militar**;
  4. Para **atividade política**;
  5. Para **capacitação** *(art. 87)*: após cada **quinquênio** (5 anos) de efetivo exercício, no interesse da Administração, por até **3 meses**, com a respectiva remuneração (não acumuláveis!);
  6. Para tratar de **interesses particulares** *(art. 91)*: a critério da Administração, ao servidor ocupante de cargo efetivo **desde que NÃO esteja em estágio probatório**, pelo prazo de até **3 anos consecutivos**, **sem remuneração**;
  7. Para desempenho de **mandato classista** (sem remuneração).
- **Concessões — Ausências sem Prejuízo (art. 97):**
  - **1 dia:** para doação de sangue;
  - **Período comprovadamente necessário** (limitado, em qualquer caso, a **2 dias** — art. 97, II, redação da Lei nº 12.998/2014): alistamento ou recadastramento eleitoral;
  - **8 dias consecutivos:** em razão de **casamento** (gala) ou **falecimento** (nojo) do cônjuge, companheiro, pais, madrasta ou padrasto, filhos, enteados, menor sob guarda ou tutela e irmãos.""",
                "fundatec_trap": "Não confunda: (1) na REMOÇÃO desloca-se o SERVIDOR no mesmo quadro; na REDISTRIBUIÇÃO desloca-se o CARGO para outro órgão/entidade do mesmo Poder! (2) Indenizações NUNCA se incorporam ao vencimento; (3) Durante o estágio probatório NÃO pode ser concedida licença para capacitação, para interesses particulares nem para mandato classista (art. 20, § 4º).",
            },
            {
                "id": "rju-deveres-proibicoes-responsabilidades",
                "heading": "3. Deveres (Art. 116), Proibições (Art. 117), Acumulação e Responsabilidades",
                "body_md": """O Regime Disciplinar (Título IV) é o trecho **mais cobrado** da Lei nº 8.112/1990 em provas para cargos técnico-administrativos.

### Deveres do Servidor (Art. 116 — Destaques)
- Exercer com zelo e dedicação as atribuições do cargo; ser leal às instituições a que servir; observar as normas legais e regulamentares;
- Cumprir as ordens superiores, **exceto quando manifestamente ilegais** (inc. IV);
- Atender com presteza ao público em geral, à expedição de certidões e às requisições para defesa da Fazenda Pública;
- **Levar as irregularidades** de que tiver ciência em razão do cargo ao conhecimento da autoridade superior ou, quando houver suspeita de envolvimento desta, ao conhecimento de outra autoridade competente para apuração (inc. VI);
- Guardar sigilo sobre assunto da repartição; manter conduta compatível com a moralidade administrativa; ser assíduo e pontual; tratar com urbanidade as pessoas;
- Representar contra ilegalidade, omissão ou abuso de poder (inc. XII).

### Proibições (Art. 117) × Penalidade Correspondente
Saber quais incisos do art. 117 levam à **advertência** e quais levam diretamente à **demissão** resolve metade das questões de Regime Disciplinar:

| Grupo no Art. 117 | Condutas Proibidas | Penalidade (Arts. 129 e 132) |
|---|---|---|
| **Incs. I a VIII e XIX** | Ausentar-se do serviço durante o expediente sem prévia autorização; retirar documento/objeto sem anuência; recusar fé a documentos públicos; opor resistência injustificada; promover manifestação de apreço/desapreço na repartição; cometer a pessoa estranha o desempenho de atribuição; coagir subordinados a filiação partidária/sindical; manter sob chefia imediata cônjuge/companheiro/parente até **2º grau**; recusar-se a atualizar dados cadastrais quando solicitado (inc. XIX). | **Advertência** (ou Suspensão na reincidência). |
| **Incs. IX a XVI** | Valer-se do cargo para lograr proveito pessoal ou de outrem; participar de gerência ou administração de sociedade privada *(exceto conselhos fiscais/adm. de estatais ou na qualidade de acionista/cotista/comanditário)*; atuar como procurador/intermediário junto a repartições públicas *(salvo benefícios previdenciários/assistenciais de parentes até 2º grau e cônjuge)*; receber propina/comissão/presente; aceitar comissão/emprego/pensão de Estado estrangeiro; praticar usura; proceder de forma desidiosa; utilizar pessoal ou recursos materiais da repartição em serviços particulares. | **DEMISSÃO** (art. 132, XIII). |
| **Incs. XVII e XVIII** | Cometer a outro servidor atribuições estranhas ao cargo *(salvo emergência/transitórias)*; exercer atividades incompatíveis com o cargo/horário. | **Suspensão** (art. 130 — violação das demais proibições que não tipifiquem demissão). |

### Acumulação (Arts. 118 a 120) e Responsabilidades (Arts. 121 a 126)
- **Acumulação:** Vedada salvo hipóteses constitucionais com compatibilidade de horários. O servidor vinculado ao regime da 8.112 que acumular licitamente 2 cargos efetivos, quando investido em **cargo de provimento em comissão**, ficará afastado de **ambos** os cargos efetivos, salvo se houver compatibilidade de horário e local com o exercício de um deles (art. 120).
- **Três esferas independentes (art. 125):** As sanções **civis, penais e administrativas** poderão cumular-se, sendo **independentes entre si**.
- **Comunicação excepcional (art. 126):** A responsabilidade administrativa do servidor será afastada **somente** no caso de **absolvição criminal que negue a existência do fato ou sua autoria**. *(Absolvição por falta de provas NÃO afasta a punição administrativa!)*
- **Responsabilidade civil (art. 122):** Decorre de ato omissivo ou comissivo, **doloso ou culposo**, que resulte em prejuízo ao erário ou a terceiros. A obrigação de reparar o dano **estende-se aos sucessores** e contra eles será executada, até o limite do valor da herança recebida (§ 3º).""",
                "fundatec_trap": "Pegadinhas clássicas do art. 117 e art. 126: (1) Parente sob chefia imediata proibido no art. 117, VIII é até o 2º GRAU civil (não 3º grau — cuidado para não confundir com a Súmula Vinculante 13 do nepotismo!); (2) O servidor PODE ser sócio cotista/acionista de empresa privada, o que é proibido é participar da GERÊNCIA ou ADMINISTRAÇÃO (inc. X); (3) Absolvição penal por 'insuficiência de provas' NÃO isenta o servidor na esfera administrativa!",
            },
            {
                "id": "rju-penalidades-prescricao-pad",
                "heading": "4. Penalidades, Prescrição, Sindicância e Processo Administrativo Disciplinar (PAD)",
                "body_md": """### As 6 Penalidades Disciplinares (Art. 127)
1. **Advertência:** aplicada **por escrito** (art. 129); registro cancelado após **3 anos** de efetivo exercício sem nova infração (art. 131).
2. **Suspensão:** reincidência em falta punida com advertência ou violação de outras proibições que não tipifiquem demissão; **não pode exceder 90 dias** (art. 130). Quando houver conveniência para o serviço, pode ser convertida em **multa na base de 50% por dia de vencimento ou remuneração**, ficando o servidor obrigado a permanecer em serviço (§ 2º). Recusa injustificada a inspeção médica: suspensão de até **15 dias** (§ 1º). Cancelamento do registro após **5 anos** (art. 131).
3. **Demissão** *(art. 132 — 13 hipóteses)*: crime contra a administração pública; **abandono de cargo** (ausência intencional > **30 dias consecutivos** — art. 138); **inassiduidade habitual** (**60 dias** interpoladamente durante **12 meses** — art. 139); improbidade administrativa; incontinência pública e conduta escandalosa; insubordinação grave; ofensa física em serviço (salvo legítima defesa); aplicação irregular de dinheiros públicos; revelação de segredo do cargo; lesão aos cofres públicos e dilapidação do patrimônio nacional; corrupção; acumulação ilegal; transgressão dos incisos IX a XVI do art. 117.
4. **Cassação de aposentadoria ou disponibilidade** *(art. 134)*: ao inativo que houver praticado, na atividade, falta punível com demissão.
5. **Destituição de cargo em comissão** *(art. 135)*: exercido por não ocupante de cargo efetivo, nos casos de suspensão ou demissão.
6. **Destituição de função comissionada**.

*(Competência — art. 141: Presidente da República, Presidentes das Casas do Legislativo, Tribunais Federais e PGR para demissão/cassação; autoridades de hierarquia imediatamente inferior para suspensão > 30 dias; chefe da repartição para advertência e suspensão até 30 dias).*

### Tabela de Prescrição (Art. 142) e Ritos Disciplinares (Arts. 143 a 182)

| Instituto | Prazo / Regra Literal | Base Legal |
|---|---|---|
| **Prescrição — Demissão / Cassação / Destituição** | **5 anos** | Art. 142, I |
| **Prescrição — Suspensão** | **2 anos** | Art. 142, II |
| **Prescrição — Advertência** | **180 dias** | Art. 142, III |
| **Termo inicial da prescrição** | Data em que o fato **se tornou conhecido** *(e NÃO a data da prática!)* | Art. 142, § 1º |
| **Infração também prevista como crime** | Aplicam-se os prazos de prescrição da **lei penal** | Art. 142, § 2º |
| **Interrupção da prescrição** | Abertura de sindicância ou instauração de PAD interrompe até a decisão final | Art. 142, § 3º |
| **Sindicância** | **30 dias** (+ 30 dias de prorrogação). Pode resultar em: arquivamento; advertência ou suspensão até **30 dias**; ou instauração de PAD. | Art. 145 |
| **Afastamento Preventivo** | Até **60 dias** (+ 60 dias), **sem prejuízo da remuneração**. | Art. 147 |
| **PAD — Rito Ordinário** | Comissão de **3 servidores estáveis** (presidente deve ter cargo efetivo superior ou igual ou escolaridade igual/superior ao indiciado). Prazo: **60 dias + 60 dias** + **20 dias** para julgamento. | Arts. 149, 152, 167 |
| **PAD — Rito Sumário** | Para acumulação ilegal, abandono de cargo e inassiduidade habitual. Comissão de **2 servidores estáveis**. Prazo: **30 dias + 15 dias** + **5 dias** para julgamento. | Arts. 133 e 140 |
| **Revisão do Processo** | A **qualquer tempo**, a pedido ou de ofício, quando surgirem fatos novos ou circunstâncias suscetíveis de justificar a inocência. **Vedada a *reformatio in pejus*** (não pode agravar a penalidade!). | Arts. 174 e 182 |""",
                "fundatec_trap": "Os 4 erros que derrubam candidatos na Lei 8.112: (1) achar que a prescrição começa na data da prática do fato — ERRADO, começa quando o fato SE TORNOU CONHECIDO (art. 142, § 1º); (2) confundir Sindicância (máximo suspensão até 30 dias) com PAD (obrigatório para suspensão > 30 dias, demissão, cassação ou destituição — art. 146); (3) achar que o afastamento preventivo corta a remuneração — ERRADO, é SEM prejuízo da remuneração (art. 147); (4) trocar abandono de cargo (> 30 dias consecutivos) por inassiduidade habitual (60 dias interpolados em 12 meses).",
            },
        ],
        "quick_review": [
            "7 formas de provimento (art. 8º): Nomeação (única originária), Promoção, Readaptação, Reversão, Aproveitamento, Reintegração e Recondução. Transferência e ascensão foram REVOGADAS.",
            "Posse = 30 dias (sem posse -> ato tornado sem efeito); Exercício = 15 dias da posse (sem exercício -> exoneração de ofício).",
            "Remoção desloca o SERVIDOR no mesmo quadro (art. 36); Redistribuição desloca o CARGO para outro órgão/entidade do mesmo Poder, sempre de ofício (art. 37).",
            "Fatores do estágio probatório (art. 20 — RAPID): Responsabilidade, Assiduidade, Produtividade, Iniciativa e Disciplina. Avaliação homologada 4 meses antes do fim.",
            "Licença capacitação = 3 meses remunerados a cada quinquênio (não acumuláveis); licença interesses particulares = até 3 anos sem remuneração (vedada no estágio probatório).",
            "Responsabilidade administrativa só é afastada pela absolvição criminal que negue a EXISTÊNCIA DO FATO ou a AUTORIA (art. 126).",
            "Penalidades: Advertência (cancelamento 3 anos), Suspensão até 90 dias (conversível em multa de 50%/dia; cancelamento 5 anos), Demissão, Cassação e Destituições.",
            "Prescrição (art. 142): 5 anos (demissão/cassação/destituição), 2 anos (suspensão) e 180 dias (advertência), contados do CONHECIMENTO do fato. Sindicância: 30+30d (pena até 30d); PAD ordinário: 60+60d + 20d (3 estáveis); Sumário: 30+15d + 5d (2 estáveis).",
        ],
    },
    # =========================================================================
    # MÓDULO LEG-03 — LEI Nº 11.892/2008 & LEI Nº 11.091/2005 (ATUALIZADA!)
    # =========================================================================
    {
        "id": "leg-03",
        "discipline": "legislacao",
        "discipline_label": "Legislação",
        "order": 3,
        "title": "Lei nº 11.892/2008 (Rede Federal / IFs) e Lei nº 11.091/2005 (PCCTAE Atualizada)",
        "subtitle": "Natureza jurídica, percentuais obrigatórios (50% / 20%) e governança dos IFs + Carreira TAE atualizada pelas Leis nº 14.695/2023 e nº 15.141/2025.",
        "priority": "Alta",
        "estimated_minutes": 50,
        "edital_items": [
            "Lei nº 11.892, de 29 de dezembro de 2008 — Institui a Rede Federal de Educação Profissional, Científica e Tecnológica e cria os Institutos Federais",
            "Lei nº 11.091, de 12 de janeiro de 2005 (atualizada pelas Leis nº 14.695/2023 e nº 15.141/2025) — Plano de Carreira dos Cargos Técnico-Administrativos em Educação (PCCTAE)",
        ],
        "sections": [
            {
                "id": "ifs-natureza-finalidades-objetivos",
                "heading": "1. Rede Federal, Natureza Jurídica, Finalidades e Percentuais Obrigatórios (Lei 11.892/08, Arts. 1º a 8º)",
                "body_md": """A **Lei nº 11.892/2008** é a certidão de nascimento dos Institutos Federais, inclusive do **Instituto Federal Farroupilha (IFFar)**, criado mediante integração do CEFET de São Vicente do Sul, da Escola Agrotécnica Federal de Alegrete e da Unidade de Ensino Descentralizada de Júlio de Castilhos (art. 5º, XXIX).

### Composição da Rede Federal (Art. 1º)
Vinculada ao **Ministério da Educação (MEC)**, é constituída pelas seguintes instituições:
1. **Institutos Federais** de Educação, Ciência e Tecnologia (IFs);
2. **Universidade Tecnológica Federal do Paraná (UTFPR)**;
3. **Centros Federais de Educação Tecnológica** Celso Suckow da Fonseca (**CEFET-RJ**) e de Minas Gerais (**CEFET-MG**);
4. **Escolas Técnicas Vinculadas às Universidades Federais**;
5. **Colégio Pedro II** *(incluído pela Lei nº 12.677/2012)*.

### Natureza Jurídica e Equiparação (Art. 2º)
- Os Institutos Federais são instituições de educação **superior, básica e profissional**, **pluricurriculares e multicampi**, especializadas na oferta de educação profissional e tecnológica nas diferentes modalidades de ensino.
- **Natureza jurídica:** **Autarquias** detentoras de **autonomia administrativa, patrimonial, financeira, didático-pedagógica e disciplinar** (art. 1º, parágrafo único).
- **Equiparação (art. 2º, § 1º):** Para efeito da incidência das disposições que regem a **regulação, avaliação e supervisão** das instituições e dos cursos de educação superior, os Institutos Federais são **equiparados às universidades federais**.
- **Autonomia de cursos (art. 2º, § 3º):** Têm autonomia para **criar e extinguir cursos**, nos limites de sua área de atuação territorial, bem como para **registrar diplomas** dos cursos por eles oferecidos, mediante autorização do seu **Conselho Superior** (aplicando-se, no caso de oferta de cursos a distância, a legislação específica).

### Finalidades, Características (Art. 6º), Objetivos (Art. 7º) e Percentuais Mínimos (Art. 8º)
- **Verticalização (art. 6º, III):** Promover a integração e a verticalização da educação básica à educação profissional e educação superior, otimizando infraestrutura, pessoal e recursos de gestão.
- **Desenvolvimento local e regional (art. 6º, II e IV):** Atuação orientada à oferta de ensino em benefício da consolidação e fortalecimento dos **arranjos produtivos, sociais e culturais locais**.
- **Objetivos do art. 7º (resumo dos 6 incisos):**
  1. Ministrar educação profissional técnica de nível médio (**prioritariamente na forma integrada**);
  2. Ministrar cursos de **formação inicial e continuada (FIC)** de trabalhadores;
  3. Realizar **pesquisa aplicada**;
  4. Desenvolver atividades de **extensão** de acordo com os princípios e finalidades da EPT;
  5. Estimular e apoiar processos educativos que levem à geração de trabalho e renda e à emancipação do cidadão;
  6. Ministrar em nível de educação superior: **a)** cursos superiores de **tecnologia**; **b)** cursos de **licenciatura** e programas especiais de formação pedagógica (sobretudo nas áreas de **ciências e matemática** e para a educação profissional); **c)** cursos de **bacharelado e engenharia**; **d)** cursos de **pós-graduação *lato sensu*** (aperfeiçoamento e especialização); **e)** cursos de **pós-graduação *stricto sensu*** (mestrado e doutorado).

### Regra de Ouro das Vagas — Art. 8º (Cobrada em Quase Toda Prova de IF!)

| Modalidade Obrigatória | Percentual Mínimo das Vagas | Detalhe Literal do Art. 8º |
|---|---|---|
| **Educação Profissional Técnica de Nível Médio** | **Mínimo de 50%** | Prioritariamente na forma de **cursos integrados**, para os concluintes do ensino fundamental e para o público da EJA. |
| **Licenciaturas e Formação Pedagógica** | **Mínimo de 20%** | Para atender aos objetivos do art. 7º, VI, *b* (formação de professores para a educação básica, sobretudo em ciências e matemática, e para a educação profissional). |""",
                "fundatec_trap": "A FUNDATEC troca sistematicamente os percentuais do art. 8º (escreve 'máximo de 50%', 'mínimo de 30% para licenciaturas' ou '20% para técnico')! Memorize: MÍNIMO 50% técnico de nível médio (prioritariamente integrado) e MÍNIMO 20% licenciaturas/formação de professores. E lembre: os 30% restantes são de livre distribuição para bacharelados, engenharias, tecnólogos e pós-graduação.",
            },
            {
                "id": "ifs-estrutura-governanca",
                "heading": "2. Estrutura Organizacional e Gestão dos IFs (Lei 11.892/08, Arts. 9º a 14)",
                "body_md": """Os Institutos Federais organizam-se em estrutura **multicampi**, com proposta orçamentária anual identificada para cada campus e a Reitoria, **exceto no que diz respeito a pessoal, encargos sociais e benefícios aos servidores** (art. 9º).

### Órgãos Superiores (Art. 10)

| Órgão Superior | Caráter | Composição Literal (Art. 10, §§ 1º a 3º) |
|---|---|---|
| **Colégio de Dirigentes (CD)** | **Consultivo** *(apenas!)* | Presidido pelo **Reitor** e integrado pelos **Pró-Reitores** e pelos **Diretores-Gerais** dos *campi* que integram o Instituto Federal. |
| **Conselho Superior (CONSUP)** | **Consultivo E Deliberativo** | Presidido pelo **Reitor**, composto por representantes dos **docentes**, dos **estudantes**, dos **servidores técnico-administrativos**, dos **egressos** da instituição, da **sociedade civil**, do **Ministério da Educação** e pelo **Colégio de Dirigentes**, assegurando-se a representação **paritária** dos segmentos que compõem a comunidade acadêmica (docentes, TAEs e discentes). |

### Reitoria, Pró-Reitorias, Reitor e Diretores-Gerais (Arts. 11 a 13)
- **Administração Executiva (art. 11):** Exercida pelo **Reitor** e **5 (cinco) Pró-Reitores**. A Reitoria é instalada em espaço físico distinto de qualquer campus (salvo exceções provisórias).
- **Pró-Reitores (art. 11, § 1º):** Escolhidos pelo Reitor dentre os servidores ocupantes de cargo efetivo da carreira docente ou de cargo efetivo com **nível superior** da carreira dos TAEs, desde que possuam o mínimo de **5 anos de efetivo exercício** em instituição federal de educação profissional e tecnológica.

| Cargo | Nomeação e Mandato | Processo de Escolha | Requisitos de Elegibilidade |
|---|---|---|---|
| **Reitor** *(Art. 12)* | Nomeado pelo **Presidente da República**; mandato de **4 anos**, permitida **1 (uma) recondução**. | Consulta à comunidade escolar de todo o IF, com peso de **1/3 para docentes**, **1/3 para TAEs** e **1/3 para discentes**. | **Apenas DOCENTE** do quadro de pessoal ativo permanente de qualquer campus do IF, com mínimo de **5 anos** de efetivo exercício em IFEPT, **E** possuir título de **doutor** OU estar posicionado nas classes **DIV ou DV** da carreira EBTT ou **Professor Associado** do Magistério Superior. |
| **Diretor-Geral de Campus** *(Art. 13)* | Nomeado pelo **Reitor**; mandato de **4 anos**, permitida **1 (uma) recondução**. | Consulta à comunidade do respectivo *campus*, com peso de **1/3 para docentes**, **1/3 para TAEs** e **1/3 para discentes**. | **Docente OU TAE de nível superior** ocupante de cargo efetivo, com mínimo de **5 anos** de efetivo exercício em IFEPT, **E** preencher ao menos 1 requisito: **(I)** requisitos de Reitor; **OU (II)** mínimo de **2 anos** em cargo/função de gestão na instituição; **OU (III)** conclusão de curso de formação para gestão na Adm. Pública. |

*(Atenção: servidores TAEs de nível superior PODEM ser Pró-Reitores e Diretores-Gerais de Campus, mas **NÃO podem** candidatar-se a Reitor segundo o art. 12, § 1º!)*""",
                "fundatec_trap": "As 3 pegadinhas preferidas da FUNDATEC na governança da Lei 11.892: (1) dizer que o Colégio de Dirigentes tem caráter deliberativo — ERRADO, o CD é APENAS CONSULTIVO; quem é consultivo e deliberativo é o Conselho Superior! (2) dizer que TAE nível superior com doutorado pode ser candidato a Reitor — ERRADO, o art. 12 restringe Reitor a DOCENTES (TAE nível superior pode ser Pró-Reitor e Diretor-Geral); (3) dizer que o mandato do Reitor/Diretor-Geral é de 4 anos 'vedada a recondução' — ERRADO, é permitida UMA recondução!",
            },
            {
                "id": "pcctae-estrutura-atribuicoes",
                "heading": "3. Plano de Carreira TAE — Estrutura, Princípios, Bolsas e Atribuições (Lei 11.091/05 + Lei 14.695/23)",
                "body_md": """A **Lei nº 11.091/2005** estrutura o **Plano de Carreira dos Cargos Técnico-Administrativos em Educação (PCCTAE)** no âmbito das Instituições Federais de Ensino (IFEs) vinculadas ao MEC. Seu cargo de **Analista de Tecnologia da Informação** pertence ao **Nível de Classificação E** (ensino superior).

### Princípios e Diretrizes da Gestão de Cargos (Art. 3º) + Novidade da Lei nº 14.695/2023
- A gestão dos cargos do PCCTAE observa: natureza do processo educativo; dinâmica dos processos de pesquisa, ensino, extensão e administração; apoio técnico-administrativo ao ensino, pesquisa e extensão; vinculação ao planejamento estratégico; investidura condicionada à aprovação em **concurso público**; desenvolvimento vinculado aos objetivos institucionais; garantia de programas de capacitação e avaliação de desempenho.
- **NOVIDADE — Bolsas para TAEs (Art. 3º, parágrafo único — incluído pela Lei nº 14.695/2023):** As Instituições Federais de Ensino ficam **autorizadas a conceder bolsas de pesquisa, de desenvolvimento, de inovação e de intercâmbio** aos ocupantes de cargo público efetivo de técnico-administrativo que estejam **efetivamente envolvidos** nessas atividades, observados os regulamentos próprios e o art. 8º. *(A mesma Lei 14.695/2023 atualizou a Lei 11.892/2008 para garantir igual fomento nos IFs!)*

### Conceitos Estruturais do PCCTAE (Art. 5º e Art. 6º)
- **Níveis de Classificação:** **5 níveis** — **A, B, C, D e E** (conjunto de cargos de mesma hierarquia, classificados a partir do requisito de escolaridade, nível de responsabilidade, conhecimentos, habilidades específicas e complexidade).
  - *Exemplos típicos:* Nível D = nível médio / técnico (ex.: Técnico em TI); **Nível E = nível superior** (ex.: Analista de TI).
- **Padrão de Vencimento:** Posição do servidor na escala de vencimento da carreira em função do nível de classificação e do desenvolvimento alcançado.
- **Ambiente Organizacional:** Área específica de atuação do servidor, integrada por atividades afins ou complementares, organizada a partir das necessidades institucionais.

### Atribuições Gerais dos Cargos do PCCTAE (Art. 8º)
São atribuições gerais dos cargos que integram o Plano de Carreira, **sem prejuízo das atribuições específicas** de cada cargo:
1. **Planejar, organizar, executar ou avaliar** as atividades inerentes ao **apoio técnico-administrativo ao ensino**;
2. **Planejar, organizar, executar ou avaliar** as atividades técnico-administrativas inerentes à **pesquisa e à extensão** nas Instituições Federais de Ensino;
3. **Executar tarefas específicas**, utilizando-se de recursos materiais, financeiros e outros de que a IFE disponha, a fim de assegurar a eficiência, a eficácia e a efetividade das atividades de ensino, pesquisa e extensão.
- **Parágrafo único:** As atribuições gerais serão exercidas de acordo com o **perfil profissional** e o **nível de classificação** do cargo.""",
                "fundatec_trap": "Atenção à atualização da Lei nº 14.695/2023! A banca pode afirmar que 'é vedada aos servidores técnico-administrativos a percepção de bolsas de pesquisa, inovação ou intercâmbio, restritas aos docentes' — ERRADO! Desde a Lei nº 14.695/2023 (art. 3º, parágrafo único da Lei 11.091/05), as IFEs estão expressamente autorizadas a conceder essas bolsas aos TAEs efetivamente envolvidos.",
            },
            {
                "id": "pcctae-desenvolvimento-iq-2025",
                "heading": "4. Desenvolvimento na Carreira e Incentivo à Qualificação Pós-Lei nº 15.141/2025",
                "body_md": """A **Lei nº 15.141, de 2 de junho de 2025** (conversão da MP nº 1.286/2024, com efeitos a partir de 1º/01/2025) promoveu a mais profunda modernização na história do PCCTAE (Lei nº 11.091/2005). Como o Edital nº 406/2026 do IFFar foi publicado em 2026, **a lei exigida na prova já é a versão atualizada!**

### O Que Mudou na Estrutura e no Desenvolvimento da Carreira (Lei nº 15.141/2025)

| Aspecto | Regra Antiga (REVOGADA / SUPERADA) | Regra Atualizada (Lei nº 15.141/2025) |
|---|---|---|
| **Matriz de Vencimentos** | 4 níveis de capacitação × 16 padrões de vencimento. | Matriz unificada em **19 padrões de vencimento** por nível de classificação (A a E). |
| **Progressão por Mérito** | Mudança de padrão a cada **18 meses** de efetivo exercício mediante avaliação de desempenho. | Mudança para o padrão imediatamente subsequente a cada **12 meses** de efetivo exercício mediante resultado fixado em programa de avaliação de desempenho (**art. 10-B, § 1º**). |
| **Capacitação na Carreira** | Progressão por Capacitação Profissional (4 níveis, interstício de 18 meses). | Substituída pela **Aceleração da Progressão por Capacitação**, exigindo interstício de **5 anos (60 meses)** de efetivo exercício + carga horária mínima de capacitação compatível com o cargo (Anexo III-A: de 40h no Nível A até **150h no Nível E**). |
| **Incentivo à Qualificação (IQ) — Vinculação à Área** | Exigia verificar se o curso tinha **relação direta ou indireta** com o ambiente organizacional (percentuais diferentes no art. 12). | **Art. 12-A (REGRA NOVA):** **Eliminada a exigência de relação direta ou indireta!** Qualquer diploma/certificado válido que exceda a escolaridade exigida para ingresso no cargo garante o percentual único da tabela. |

### Tabela Oficial Atualizada do Incentivo à Qualificação (Anexo IV / Art. 12-A)

| Nível de Escolaridade Formal Superior ao Exigido para o Cargo | Percentual sobre o Padrão de Vencimento |
|---|---|
| Ensino Fundamental completo | **10%** |
| Ensino Médio completo | **15%** |
| Ensino Médio profissionalizante ou com curso técnico completo | **20%** |
| **Curso de Graduação completo** | **25%** |
| **Especialização** (carga horária igual ou superior a 360h) | **30%** |
| **Mestrado** | **52%** |
| **Doutorado** | **75%** |

### Regras Complementares do Incentivo à Qualificação (IQ) e da CIS
- **Não cumulatividade:** Os percentuais do IQ **NÃO são acumuláveis** entre si — prevalece sempre o de maior valor quando o servidor apresenta nova titulação superior.
- **Aposentadorias e Pensões:** O IQ **incorpora-se** aos respectivos proventos de aposentadoria e pensão, **desde que** o certificado/diploma tenha sido obtido **até a data** em que se deu a aposentadoria ou a instituição da pensão.
- **Ingresso na Carreira (art. 9º):** Faz-se no **padrão inicial** do respectivo nível de classificação, mediante concurso público de provas ou de provas e títulos.
- **Comissão Interna de Supervisão do PCCTAE — CIS (art. 22, § 3º):** Cada IFE contará com uma CIS composta por servidores integrantes do PCCTAE, com finalidade de acompanhar, orientar, fiscalizar e avaliar a implementação do Plano de Carreira na instituição.""",
                "fundatec_trap": "ALERTA MÁXIMO DE ATUALIZAÇÃO 2025/2026! Materiais antigos ainda trazem: (1) interstício de 18 meses para progressão por mérito — AGORA É 12 MESES (art. 10-B, § 1º); (2) tabela antiga de IQ diferenciando 'relação direta' vs 'relação indireta' — FOI REVOGADA pelo art. 12-A (Lei 15.141/2025), hoje os percentuais são ÚNICOS (Graduação 25%, Especialização 30%, Mestrado 52%, Doutorado 75%) independentemente da área! (3) Matriz com 16 padrões × 4 níveis — AGORA SÃO 19 PADRÕES de vencimento.",
            },
        ],
        "quick_review": [
            "Lei 11.892/08: IFs são autarquias multicampi e pluricurriculares, equiparadas às universidades federais para regulação, avaliação e supervisão de cursos superiores (art. 2º, § 1º).",
            "Art. 8º da Lei 11.892/08: mínimo de 50% das vagas para técnico de nível médio (prioritariamente integrado) e mínimo de 20% para licenciaturas/formação pedagógica.",
            "Art. 10: Colégio de Dirigentes (CD) = apenas CONSULTIVO; Conselho Superior (CONSUP) = CONSULTIVO E DELIBERATIVO (com representação paritária dos segmentos internos).",
            "Reitor (art. 12) e Diretor-Geral (art. 13): mandato de 4 anos, permitida 1 recondução, consulta 1/3 docentes, 1/3 TAEs, 1/3 discentes. Reitor = apenas docente (5 anos + doutor ou DIV/DV/Associado); Diretor-Geral e Pró-Reitor = docente ou TAE nível superior (5 anos).",
            "Lei 14.695/2023 incluiu o parágrafo único no art. 3º da Lei 11.091/05 autorizando bolsas de pesquisa, desenvolvimento, inovação e intercâmbio aos TAEs envolvidos.",
            "Lei 15.141/2025 reestruturou o PCCTAE em 19 padrões de vencimento (níveis A–E), reduziu a Progressão por Mérito para 12 meses (art. 10-B) e instituiu a Aceleração da Progressão por Capacitação (interstício de 5 anos/60 meses).",
            "Incentivo à Qualificação pós-Lei 15.141/2025 (art. 12-A): acabou a exigência de relação direta/indireta! Percentuais únicos: EF 10%, EM 15%, Técnico 20%, Graduação 25%, Especialização (≥ 360h) 30%, Mestrado 52%, Doutorado 75% (não acumuláveis).",
        ],
    },
    # =========================================================================
    # MÓDULO LEG-04 — ÉTICA, IMPROBIDADE (PÓS-2021) E PREVENÇÃO AO ASSÉDIO
    # =========================================================================
    {
        "id": "leg-04",
        "discipline": "legislacao",
        "discipline_label": "Legislação",
        "order": 4,
        "title": "Ética Pública, Improbidade Administrativa (pós-2021) e Prevenção ao Assédio Sexual",
        "subtitle": "Decreto nº 1.171/1994, Lei nº 8.429/1992 atualizada pela Lei nº 14.230/2021 e Lei nº 14.540/2023.",
        "priority": "Alta",
        "estimated_minutes": 50,
        "edital_items": [
            "Decreto nº 1.171, de 22 de junho de 1994 — Código de Ética Profissional do Servidor Público Civil do Poder Executivo Federal",
            "Lei nº 8.429, de 2 de junho de 1992 (atualizada pela Lei nº 14.230/2021) — Lei de Improbidade Administrativa",
            "Lei nº 14.540, de 3 de abril de 2023 — Programa de Prevenção e Enfrentamento ao Assédio Sexual e demais Crimes contra a Dignidade Sexual e à Violência Sexual na Administração Pública",
        ],
        "sections": [
            {
                "id": "etica-decreto-1171",
                "heading": "1. Código de Ética do Servidor Público Federal (Decreto nº 1.171/1994)",
                "body_md": """O **Decreto nº 1.171/1994** aplica-se aos servidores públicos civis do **Poder Executivo Federal** (incluindo autarquias como o IFFar) e possui um estilo textual altamente filosófico e deontológico que a FUNDATEC explora de forma literal.

### Regras Deontológicas Fundamentais (Capítulo I, Seção I — Incisos I a XIII)
- **Legalidade + Moralidade (inc. II e III):** O servidor não poderá jamais desprezar o **elemento ético** de sua conduta. Não terá que decidir somente entre o legal e o ilegal, o justo e o injusto, o conveniente e o inconveniente, o oportuno e o inoportuno, mas principalmente entre o **honesto e o desonesto** (CF, art. 37). A moralidade da Administração Pública **não se limita** à distinção entre o bem e o mal, devendo ser acrescida da ideia de que o **fim é sempre o bem comum**.
- **Remuneração e Tributos (inc. IV):** A remuneração do servidor é custeada pelos tributos pagos direta ou indiretamente por todos, até por ele próprio — por isso a moralidade se integra no Direito como elemento indissociável.
- **Vida Particular (inc. VI):** A função pública deve ser tida como exercício profissional e, portanto, **se integra na vida particular** de cada servidor público. Fatos e atos da vida privada poderão acrescer ou diminuir o seu bom conceito na vida funcional.
- **Publicidade e Transparência (inc. VII):** Salvo os casos de **segurança nacional**, **investigações policiais** ou **interesse superior do Estado e da Administração Pública**, a serem preservados em processo previamente declarado sigiloso, a publicidade de qualquer ato administrativo constitui **requisito de eficácia e moralidade**.
- **Cortesia e Filas (inc. IX e X):** A cortesia, a boa vontade, o cuidado e o tempo dedicados ao serviço público caracterizam o esforço pela disciplina. **Deixar o servidor público qualquer pessoa à espera de solução** que compete ao setor em que exerça suas funções, permitindo a formação de longas filas ou outra espécie de atraso na prestação do serviço, **não caracteriza apenas atitude contra a ética ou ato de desumanidade, mas principalmente grave dano moral aos usuários dos serviços públicos**.
- **Assiduidade (inc. XII):** Toda ausência injustificada do servidor de seu local de trabalho é fator de **desmoralização do serviço público**, o que quase sempre conduz à desordem nas relações humanas.

### Principais Deveres (Seção II — Inc. XIV) e Vedações (Seção III — Inc. XV)
- **Deveres (XIV):** Desempenhar a tempo as atribuições; exercer com rapidez, perfeição e rendimento; ser probo, reto, leal e justo; jamais retardar prestação de contas; tratar cuidadosamente os usuários; ter consciência de que seu trabalho é regido por princípios éticos; resistir a pressões de superiores ou interessados; comunicar imediatamente a superiores todo ato ou fato contrário ao interesse público; manter-se atualizado com instruções e normas; apresentar-se ao trabalho com vestimentas adequadas ao exercício da função.
- **Vedações (XV):** Usar do cargo/função para obter favorecimento; prejudicar deliberadamente a reputação de outros servidores ou cidadãos; ser conivente com erro ou infração ao Código de Ética; usar de artifícios para procrastinar ou dificultar o exercício regular de direito; deixar de utilizar os avanços técnicos e científicos ao seu alcance; **apresentar-se embriagado no serviço ou fora dele habitualmente** (alínea *n*); dar o seu concurso a qualquer instituição que atente contra a moral, a honestidade ou a dignidade da pessoa humana; exercer atividade profissional aética ou ligar seu nome a empreendimentos de cunho duvidoso.

### Das Comissões de Ética (Capítulo II — Incisos XVI a XXIV)
- **Obrigatoriedade (inc. XVI):** Em todos os órgãos e entidades da Administração Pública Federal direta, indireta autárquica e fundacional, ou em qualquer órgão ou entidade que exerça atribuições delegadas pelo poder público, deverá ser criada uma **Comissão de Ética**, encarregada de orientar e aconselhar sobre a ética profissional do servidor.
- **ÚNICA Penalidade Aplicável (inc. XXII):** A pena aplicável ao servidor público pela Comissão de Ética é a de **CENSURA**, e sua fundamentação constará do respectivo **parecer**, assinado por **todos os seus integrantes**, com **ciência do faltoso**.
- **Conceito Amplo de Servidor Público (inc. XXIV):** Para fins de apuração do comprometimento ético, entende-se por servidor público todo aquele que, por força de lei, contrato ou qualquer ato jurídico, preste serviços de natureza permanente, temporária ou excepcional, **ainda que sem retribuição financeira**, desde que ligado direta ou indiretamente a qualquer órgão do poder estatal.""",
                "fundatec_trap": "As 3 questões campeãs do Decreto 1.171/94: (1) A Comissão de Ética NÃO aplica advertência, suspensão ou demissão — a ÚNICA pena que ela aplica é a CENSURA (inc. XXII), mediante parecer assinado por TODOS os integrantes; (2) A vida privada do servidor IMPORTA sim para a ética pública (inc. VI — integra-se à vida funcional); (3) Estagiários, voluntários e colaboradores SEM remuneração estão SIM sujeitos ao Código de Ética (inc. XXIV)!",
            },
            {
                "id": "improbidade-elementos-categorias",
                "heading": "2. Lei de Improbidade Administrativa (Lei 8.429/92 Pós-Lei 14.230/2021): Dolo e Categorias",
                "body_md": """A **Lei nº 14.230/2021** reformulou radicalmente a Lei nº 8.429/1992 (LIA). Em provas de 2025/2026, a FUNDATEC testa diretamente o domínio dessas mudanças — especialmente a **exigência de dolo específico** e o **rol taxativo do art. 11**.

### Pilares do Novo Sistema de Improbidade (Art. 1º)
- **Exigência de DOLO ESPECÍFICO (art. 1º, §§ 1º e 2º):** Consideram-se atos de improbidade administrativa as condutas **dolosas** tipificadas nos arts. 9º, 10 e 11, ressalvados tipos previstos em leis especiais. Considera-se **dolo** a **vontade livre e consciente de alcançar o resultado ilícito** tipificado nos arts. 9º, 10 e 11, **não bastando a voluntariedade do agente**.
- **FIM DA MODALIDADE CULPOSA:** Não existe mais ato de improbidade culposo em nenhuma categoria (nem mesmo no art. 10 — dano ao erário!).
- **Mero exercício da função sem fim ilícito (art. 1º, § 3º):** O mero exercício da função ou desempenho de competências públicas, **sem comprovação de ato doloso com fim ilícito**, afasta a responsabilidade por ato de improbidade administrativa.
- **Divergência interpretativa (art. 1º, § 8º):** Não configura improbidade a ação ou omissão decorrente de divergência interpretativa da lei, baseada em jurisprudência, ainda que não pacificada.
- **Sujeito Ativo (arts. 2º e 3º):** Agente público (político, servidor ou todo aquele que exerce, ainda que transitoriamente ou sem remuneração, mandato, cargo, emprego ou função) **E** o particular (terceiro) que **induza ou concorra dolosamente** para a prática do ato. *(Obs.: não existe ação de improbidade exclusivamente contra particular sem a participação de ao menos um agente público!).*

### As 3 Categorias de Atos de Improbidade (Arts. 9º, 10 e 11)

| Categoria | Artigo | Elemento Subjetivo | Natureza do Rol | Exemplos Clássicos |
|---|---|---|---|---|
| **Enriquecimento Ilícito** | **Art. 9º** | **Dolo específico** | **Exemplificativo** ("notadamente") | Receber vantagem econômica indevida; utilizar obra/serviço/veículo/servidor público em proveito próprio; evolução patrimonial desproporcional à renda. |
| **Prejuízo ao Erário** | **Art. 10** | **Dolo específico** *(extinta a culpa!)* | **Exemplificativo** ("notadamente") | Frustrar ilicitamente processo licitatório acarretando perda patrimonial efetiva; doar bem público sem formalidades legais; liberar verba pública sem observância das normas; conceder benefício fiscal sem lei. |
| **Atentam contra os Princípios da Adm. Pública** | **Art. 11** | **Dolo específico** + exigência de **lesividade relevante** (§ 4º) | **TAXATIVO** *(pós-Lei 14.230/21 — caiu o termo "notadamente"!)* | Revelar fato/circunstância sigilosa com proveito/dano; negar publicidade a atos oficiais; frustrar a licitude de **concurso público** (inc. V); deixar de prestar contas; praticar **nepotismo** (inc. XI); promoção pessoal com verba pública (inc. XII). |""",
                "fundatec_trap": "As 2 maiores pegadinhas da Nova LIA: (1) afirmar que 'os atos que causam prejuízo ao erário (art. 10) admitem modalidade dolosa ou culposa' — ERRADO! Desde a Lei nº 14.230/2021, TODAS as modalidades exigem DOLO ESPECÍFICO; (2) afirmar que o rol do art. 11 (princípios) é exemplificativo — ERRADO! Os arts. 9º e 10 continuam exemplificativos ('notadamente'), mas o art. 11 tornou-se ROL TAXATIVO!",
            },
            {
                "id": "improbidade-sancoes-prescricao-legitimidade",
                "heading": "3. Sanções (Art. 12), Prescrição (Art. 23) e Legitimidade Ativa na LIA",
                "body_md": """### Quadro Completo das Sanções do Art. 12 (Redação da Lei nº 14.230/2021)

| Sanção | Art. 9º (Enriquecimento Ilícito) — Inc. I | Art. 10 (Prejuízo ao Erário) — Inc. II | Art. 11 (Princípios) — Inc. III |
|---|---|---|---|
| **Perda dos bens/valores acrescidos ilicitamente** | **SIM** | **SIM** *(se concorrer essa circunstância)* | **NÃO** |
| **Perda da função pública** | **SIM** *(atinge apenas o vínculo de mesma qualidade/natureza — § 1º)* | **SIM** | **NÃO** *(retirada pela Lei 14.230/21!)* |
| **Suspensão dos direitos políticos** | **Até 14 anos** | **Até 12 anos** | **NÃO** *(retirada pela Lei 14.230/21!)* |
| **Multa civil** | Equivalente ao **valor do acréscimo patrimonial** *(pode ser aumentada até o dobro se ineficaz — § 2º)* | Equivalente ao **valor do dano** *(pode ser aumentada até o dobro — § 2º)* | **Até 24 vezes** o valor da remuneração percebida pelo agente |
| **Proibição de contratar com o Poder Público / receber incentivos** | **Não superior a 14 anos** | **Não superior a 12 anos** | **Não superior a 4 anos** |

*(Observações cruciais do art. 12: as sanções podem ser aplicadas **isolada ou cumulativamente**; a perda da função pública e a suspensão dos direitos políticos só se efetivam com o **trânsito em julgado** da sentença condenatória — art. 20; o ressarcimento integral do dano patrimonial é sempre obrigatório quando houver dano efetivo).*

### Prescrição (Art. 23) — Lei Seca × Entendimento Atual do STF
- **Regra geral (art. 23, *caput*):** A ação para a aplicação das sanções prescreve em **8 (oito) anos**, contados a partir da **ocorrência do fato** ou, no caso de infrações permanentes, do **dia em que cessou a permanência**.
- **Inquérito Civil (art. 23, § 1º e § 2º):** A instauração de inquérito civil ou processo administrativo suspende o curso da prescrição por, no máximo, **180 dias corridos**; o inquérito civil deverá ser concluído em **365 dias corridos** (prorrogável uma única vez por igual período).
- **Interrupção e Prescrição Intercorrente (art. 23, §§ 4º, 5º e 8º):**
  - *Texto literal da Lei nº 14.230/2021:* Interrompida a prescrição (ex.: ajuizamento da ação, publicação de sentença condenatória), o prazo recomeça a correr do dia da interrupção **pela metade** (**4 anos** — prescrição intercorrente).
  - *Nota Jurisprudencial (STF — ADI 7.236):* O STF declarou inconstitucional a redução do prazo pela metade (4 anos) após os marcos interruptivos, determinando que o prazo volte a correr por inteiro (**8 anos**), observado um **teto prescricional máximo de 20 anos**. **Na prova FUNDATEC:** leia atentamente se a questão pede *"segundo o texto expresso da Lei nº 8.429/1992"* (8 anos / 4 anos intercorrente) ou *"conforme entendimento do STF"*.
- **Independência do ressarcimento (Tema 897 STF):** São **imprescritíveis** as ações de ressarcimento ao erário fundadas na prática de ato **doloso** tipificado na Lei de Improbidade Administrativa.

### Legitimidade Ativa e Acordo de Não Persecução Civil (Arts. 17 e 17-B)
- **Legitimidade ativa (art. 17 + STF ADIs 7.042 e 7.043):** A redação literal dada pela Lei nº 14.230/2021 tentou conferir legitimidade ativa exclusiva ao Ministério Público, **mas o STF (ADIs 7.042 e 7.043)** declarou inconstitucional a exclusividade e restabeleceu a **legitimidade ativa concorrente e disjuntiva** do **Ministério Público E da pessoa jurídica interessada** (ente público lesado), bem como a legitimidade de ambos para celebrar o **Acordo de Não Persecução Civil (ANPC — art. 17-B)**.""",
                "fundatec_trap": "A tabela de sanções do art. 12 é ouro puro para a FUNDATEC! Note as 3 armadilhas favoritas: (1) não existem mais prazos mínimos na suspensão de direitos políticos (era '8 a 10 anos', '5 a 8 anos', '3 a 5 anos') — hoje são TETOS: ATÉ 14 anos (art. 9º), ATÉ 12 anos (art. 10) e ZERO (não se aplica!) no art. 11; (2) no art. 11 também NÃO há perda da função pública; (3) na prescrição, o marco inicial deixou de ser o término do mandato — agora são 8 ANOS contados da OCORRÊNCIA DO FATO!",
            },
            {
                "id": "assedio-lei-14540",
                "heading": "4. Prevenção e Enfrentamento ao Assédio Sexual na Administração Pública (Lei nº 14.540/2023)",
                "body_md": """A **Lei nº 14.540, de 3 de abril de 2023**, instituiu o **Programa de Prevenção e Enfrentamento ao Assédio Sexual e demais Crimes contra a Dignidade Sexual e à Violência Sexual** no âmbito da Administração Pública. Por ser lei recente e muito valorizada nos editais de Institutos Federais, tem altíssima probabilidade de cobrança literal!

### Abrangência e Conceitos (Arts. 1º a 3º e Art. 6º)
- **Abrangência direta (art. 1º e art. 2º, *caput*):** Aplica-se aos órgãos e entidades da **Administração Pública direta e indireta**, **federal, estadual, distrital e municipal**.
- **Instituições privadas prestadoras de serviço público (art. 2º, § 1º e art. 6º):** Estende-se às instituições privadas em que sejam prestados serviços públicos por meio de **concessão, permissão, autorização** ou qualquer outra forma de delegação — sendo a aplicação condicionada à **regulamentação** pelo respectivo ente federativo (art. 6º).
- **Educação Básica (art. 2º, § 2º):** Nas **duas primeiras etapas** da educação básica (educação infantil e ensino fundamental), a aplicação do Programa restringe-se à **formação continuada dos profissionais da educação**.
- **Parâmetros conceituais (art. 3º):** Para fins da Lei, aplicam-se as definições de assédio sexual, demais crimes contra a dignidade sexual e violência sexual previstas no **Código Penal**, na **Lei Maria da Penha** (Lei nº 11.340/2006) e na **Lei nº 13.431/2017** (sistema de garantia de direitos de crianças e adolescentes vítimas ou testemunhas de violência).

### Objetivos do Programa (Art. 4º)
1. **Prevenir e enfrentar** a prática do assédio sexual, demais crimes contra a dignidade sexual e todas as formas de violência sexual nos órgãos e entidades abrangidos;
2. **Capacitar os agentes públicos** para o desenvolvimento e a implementação de ações destinadas à discussão, à prevenção, à orientação e à solução do problema;
3. **Implementar e disseminar campanhas educativas** sobre as condutas e comportamentos que caracterizam o assédio sexual e demais violências sexuais, com vistas à conscientização dos agentes públicos e da sociedade, de modo a possibilitar a **rápida identificação** dessas condutas e a **celeridade na adoção de medidas de repressão**.

### Diretrizes, Sigilo, Dever de Colaborar, Proteção contra Retaliações e Prazos (Arts. 5º, 7º e 8º)
- **Diretrizes obrigatórias (art. 5º):**
  - Esclarecimento conceitual claro dos elementos que caracterizam o assédio e a violência sexual;
  - Fornecimento de **materiais educativos e informativos** com exemplos práticos de condutas ilícitas;
  - Implementação de **boas práticas** preventivas na rotina administrativa;
  - **Divulgação ampla dos canais acessíveis e seguros de denúncia**, com procedimentos claros que assegurem o **sigilo** e o devido processo legal;
  - **Acompanhamento psicológico** e orientação às vítimas e demais envolvidos, bem como célere encaminhamento às instâncias correcionais;
  - **Capacitação obrigatória (presencial ou a distância)** contemplando conteúdos mínimos: causas estruturantes, consequências para a saúde das vítimas, meios de identificação e desdobramentos jurídicos (administrativos, civis e penais) e direitos/serviços de proteção às vítimas.
- **Dever de Colaborar e Denunciar:** Qualquer pessoa que tiver conhecimento da prática de assédio sexual ou violência sexual tem o dever de colaborar com os procedimentos administrativos internos e externos e acionar os canais competentes.
- **Apuração de Retaliações (art. 5º, § 2º):** Serão rigorosamente apuradas eventuais **retaliações** praticadas contra:
  1. **Vítimas** de assédio sexual, crimes contra a dignidade sexual ou violência sexual;
  2. **Testemunhas**;
  3. **Auxiliares** em investigações ou em processos que apurem tais condutas.
- **Guarda de Registros de Capacitação (art. 7º):** Os órgãos e entidades devem manter arquivados, em meio físico ou eletrônico, pelo prazo de **5 (cinco) anos**, os registros de frequência dos servidores/agentes nos programas de capacitação.
- **Monitoramento (art. 8º):** O Poder Executivo monitorará o desenvolvimento do Programa para subsidiar o planejamento de ações futuras.""",
                "fundatec_trap": "Três detalhes cirúrgicos da Lei nº 14.540/2023 que a FUNDATEC explora: (1) ela NÃO se limita à União — abrange Administração direta e indireta federal, estadual, distrital e municipal, além de concessionárias/permissionárias privadas (após regulamentação); (2) o prazo de guarda dos registros de frequência das capacitações é de 5 ANOS (art. 7º); (3) a proteção contra retaliações (art. 5º, § 2º) alcança não só a vítima, mas também TESTEMUNHAS e AUXILIARES em investigações ou processos!",
            },
        ],
        "quick_review": [
            "Decreto 1.171/94: A ÚNICA penalidade aplicada pela Comissão de Ética é a CENSURA, em parecer assinado por todos os integrantes, com ciência do faltoso (inc. XXII).",
            "Decreto 1.171/94: A função pública integra-se na vida particular do servidor (inc. VI); aplica-se inclusive a quem presta serviço sem retribuição financeira (inc. XXIV); deixar usuário esperando em fila gera grave dano moral (inc. X).",
            "Lei 8.429/92 pós-Lei 14.230/2021: Exige DOLO ESPECÍFICO em todas as 3 categorias (arts. 9º, 10 e 11) — foi EXTINTA a improbidade culposa!",
            "Rol dos atos de improbidade: Arts. 9º e 10 = exemplificativos; Art. 11 (violação de princípios) = ROL TAXATIVO + exigência de lesividade relevante.",
            "Sanções do art. 12: Art. 9º (até 14 anos suspensão direitos políticos/proibição contratar + perda função/bens + multa = acréscimo); Art. 10 (até 12 anos + perda função + multa = dano); Art. 11 (SEM perda da função e SEM suspensão de direitos políticos — apenas multa até 24x remuneração + proibição contratar até 4 anos).",
            "Prescrição na LIA (art. 23): 8 anos contados da ocorrência do fato (ou cessação da permanência). Texto literal prevê intercorrente pela metade (4 anos), afastada pelo STF (ADI 7.236) que manteve 8 anos inteiros após interrupção. Legitimidade: MP e ente lesado (STF ADIs 7.042/7.043).",
            "Lei 14.540/2023: Abrange Adm. direta/indireta de todos os entes + delegatárias privadas após regulamentação; assegura sigilo nas denúncias, apuração de retaliações (vítimas, testemunhas e auxiliares) e guarda dos registros de capacitação por 5 anos (art. 7º).",
        ],
    },
    # =========================================================================
    # MÓDULO LEG-05 — PROCESSO ADMINISTRATIVO FEDERAL (9.784/99) & LDB (9.394/96)
    # =========================================================================
    {
        "id": "leg-05",
        "discipline": "legislacao",
        "discipline_label": "Legislação",
        "order": 5,
        "title": "Processo Administrativo Federal (Lei nº 9.784/1999) e LDB (Lei nº 9.394/1996)",
        "subtitle": "Princípios, competência/delegação, impedimento × suspeição, prazos, anulação/revogação na Lei 9.784/99 + Princípios, níveis, EPT e Educação Superior na LDB.",
        "priority": "Alta",
        "estimated_minutes": 50,
        "edital_items": [
            "Lei nº 9.784, de 29 de janeiro de 1999 — Regula o processo administrativo no âmbito da Administração Pública Federal",
            "Lei nº 9.394, de 20 de dezembro de 1996 — Lei de Diretrizes e Bases da Educação Nacional (LDB)",
        ],
        "sections": [
            {
                "id": "paf-principios-direitos-competencia",
                "heading": "1. Lei nº 9.784/1999: Âmbito, Princípios, Direitos/Deveres e Competência",
                "body_md": """A **Lei nº 9.784/1999** estabelece normas básicas sobre o processo administrativo no âmbito da **Administração Federal direta e indireta**, aplicando-se também aos órgãos dos **Poderes Legislativo e Judiciário da União, quando no desempenho de função administrativa** (art. 1º, § 1º). *(Processos administrativos específicos continuam regidos por lei própria, aplicando-se a Lei 9.784 apenas subsidiariamente — art. 69).*

### Princípios Expressos (Art. 2º, *caput*)
Além do LIMPE constitucional, o art. 2º da Lei 9.784/99 lista **11 princípios expressos**:
**Legalidade, finalidade, motivação, razoabilidade, proporcionalidade, moralidade, ampla defesa, contraditório, segurança jurídica, interesse público e eficiência.**
- **Vedação de aplicação retroativa de nova interpretação (art. 2º, parágrafo único, XIII):** É **vedada** a aplicação retroativa de nova interpretação da norma administrativa!
- **Gratuidade (art. 2º, parágrafo único, XI):** Proibição de cobrança de despesas processuais, **ressalvadas as previstas em lei**.
- **Formalismo moderado (art. 2º, VIII–IX e art. 22):** Os atos do processo administrativo **não dependem de forma determinada**, senão quando a lei expressamente a exigir; reconhecimento de firma só se houver dúvida de autenticidade.

### Direitos (Art. 3º) e Deveres (Art. 4º) do Administrado
- **Direitos (art. 3º):** Ser tratado com respeito pelas autoridades; ter ciência da tramitação, vista dos autos, cópias e conhecimento das decisões; formular alegações e apresentar documentos antes da decisão; **fazer-se assistir, facultativamente, por advogado**, salvo quando obrigatória a representação por força de lei *(Súmula Vinculante 5 do STF: a falta de defesa técnica por advogado no PAD não ofende a Constituição)*.
- **Deveres (art. 4º):** Expor os fatos conforme a verdade; proceder com lealdade, urbanidade e boa-fé; não agir de modo temerário; prestar informações solicitadas e colaborar para o esclarecimento dos fatos.

### Competência, Delegação e Avocação (Arts. 11 a 17)
- A competência é **irrenunciável** (art. 11), salvo os casos de delegação e avocação legalmente admitidos.
- **Delegação (arts. 12 e 14):** Pode ser feita a outros órgãos ou titulares, **ainda que estes não lhe sejam hierarquicamente subordinados**, quando conveniente por razões técnicas, sociais, econômicas, jurídicas ou territoriais. O ato de delegação e sua revogação devem ser **publicados no meio oficial**, e o ato delegado considera-se editado pelo **delegado** (art. 14, § 3º).
- **VEDAÇÕES ABSOLUTAS À DELEGAÇÃO (Art. 13) — Mnemônico CE-NO-RA:**
  1. **CE** — Matérias de **C**ompetência **E**xclusiva do órgão ou autoridade;
  2. **NO** — Edição de atos de caráter **NO**rmativo;
  3. **RA** — Decisão de **R**ecursos **A**dministrativos.
- **Avocação (art. 15):** Permitida em **caráter excepcional** e por **motivos relevantes devidamente justificados**, sempre de competência atribuída a órgão **hierarquicamente inferior** (temporária!).""",
                "fundatec_trap": "O art. 13 (CE-NO-RA) é disparado o artigo mais cobrado da Lei 9.784/99! Não caia em duas armadilhas: (1) a delegação PODE ocorrer mesmo SEM subordinação hierárquica (art. 12), enquanto a AVOCAÇÃO exige hierarquia (órgão inferior — art. 15); (2) a assistência por advogado é FACULTATIVA como regra (art. 3º, IV), e não obrigatória!",
            },
            {
                "id": "paf-impedimento-prazos-anulacao",
                "heading": "2. Lei nº 9.784/1999: Impedimento × Suspeição, Motivação, Prazos, Recursos e Decadência",
                "body_md": """### Impedimento (Art. 18 — Objetivo) × Suspeição (Art. 20 — Subjetivo)

| Característica | Impedimento (Art. 18) | Suspeição (Art. 20) |
|---|---|---|
| **Natureza** | Presunção **absoluta** (critérios objetivos). | Presunção **relativa** (critério subjetivo). |
| **Hipóteses** | **I)** interesse direto ou indireto na matéria; **II)** participou ou venha a participar como perito, testemunha ou representante (ou cônjuge/companheiro/parente até **3º grau**); **III)** esteja litigando judicial ou administrativamente com o interessado ou respectivo cônjuge/companheiro. | **Amizade íntima** ou **inimizade notória** com algum dos interessados ou com os respectivos cônjuges, companheiros, parentes e afins até o **3º grau**. |
| **Dever de comunicar** | O servidor **DEVE comunicar** o impedimento; a omissão constitui **falta grave** para efeitos disciplinares (art. 19). | Pode ser arguida pelo interessado; o indeferimento da alegação de suspeição pode ser objeto de recurso, **sem efeito suspensivo** (art. 21). |

### Motivação Obrigatória (Art. 50), Anulação × Revogação (Art. 53) e Decadência (Art. 54)
- **Motivação (art. 50):** Os atos administrativos deverão ser motivados (fatos e fundamentos jurídicos) quando: neguem, limitem ou afetem direitos/interesses; imponham deveres, encargos ou sanções; decidam processos de concurso ou seleção pública; dispensem/inexigibilidade de licitação; decidam recursos; decorram de reexame de ofício; deixem de aplicar jurisprudência firmada; ou importem anulação, revogação, suspensão ou convalidação de ato administrativo. *(Permite motivação *aliunde* — declaração de concordância com fundamentos de pareceres/decisões anteriores — § 1º).*
- **Autotutela (art. 53):** A Administração **DEVE anular** seus próprios atos, quando eivados de vício de **legalidade**, e **PODE revogá-los** por motivo de **conveniência ou oportunidade**, respeitados os **direitos adquiridos**.
- **Convalidação (art. 55):** Em decisão na qual se evidencie não acarretarem lesão ao interesse público nem prejuízo a terceiros, os atos com **defeitos sanáveis** poderão ser **convalidados** pela própria Administração.
- **Decadência de 5 anos (art. 54):** O direito da Administração de anular os atos administrativos de que decorram **efeitos favoráveis** para os destinatários **decai em 5 (cinco) anos**, contados da data em que foram praticados, **salvo comprovada má-fé**. *(No caso de efeitos patrimoniais contínuos, o prazo conta-se da percepção do primeiro pagamento — § 1º).*

### Tabela de Prazos da Lei nº 9.784/1999 (Memorize Todos!)

| Ato Processual | Prazo Legal | Base Legal |
|---|---|---|
| **Prática de atos pelo órgão/servidor (regra geral)** | **5 dias** *(salvo motivo de força maior; prorrogável por igual período se justificado)* | Art. 24 |
| **Intimação do interessado** | Antecedência mínima de **3 dias úteis** quanto à data de comparecimento | Art. 26, § 2º |
| **Emissão de parecer por órgão consultivo** | Máximo de **15 dias** *(salvo norma especial ou necessidade justificada)* | Art. 42 |
| **Manifestação do interessado após instrução** | Máximo de **10 dias** *(salvo outro prazo fixado)* | Art. 44 |
| **Decisão administrativa após concluída a instrução** | Até **30 dias**, prorrogável por igual período expressamente motivado | Art. 49 |
| **Interposição de Recurso Administrativo** | **10 dias**, contados da ciência ou divulgação oficial | Art. 59 |
| **Decisão do Recurso Administrativo** | Máximo de **30 dias** *(prorrogável por igual período ante justificativa)* | Art. 59, § 1º |
| **Reconsideração pela autoridade recorrida** | **5 dias** (se não reconsiderar, encaminha à autoridade superior) | Art. 56, § 1º |
| **Tramitação máxima de recursos** | No máximo por **3 instâncias administrativas** *(salvo disposição legal diversa)* | Art. 57 |
| **Contagem de prazos (art. 66)** | Exclui o dia do começo e inclui o do vencimento; prazo em **dias** conta-se de modo **contínuo** (corridos!), prorrogando-se para o 1º dia útil seguinte se vencer em dia sem expediente; prazo em meses/anos conta-se de data a data. | Art. 66 |

*(Recursos: em regra **NÃO têm efeito suspensivo**, salvo receio de prejuízo de difícil ou incerta reparação — art. 61; cabe **reformatio in pejus** no recurso — art. 64, parágrafo único, desde que o recorrente seja cientificado antes para formular alegações — **NÃO cabe** *reformatio in pejus* na **revisão** — art. 65, parágrafo único!)*""",
                "fundatec_trap": "Quatro campeãs da FUNDATEC na Lei 9.784: (1) confundir Impedimento (objetivo, omissão é falta grave) com Suspeição (amizade íntima/inimizade notória); (2) no RECURSO administrativo PODE agravar a situação do recorrente (art. 64, § único), mas na REVISÃO NÃO PODE (art. 65, § único); (3) o recurso tramita por no máximo 3 instâncias e em regra NÃO tem efeito suspensivo; (4) o prazo de 5 anos do art. 54 para anular atos favoráveis é de DECADÊNCIA e NÃO se aplica em caso de comprovada MÁ-FÉ!",
            },
            {
                "id": "ldb-principios-niveis-modalidades",
                "heading": "3. LDB (Lei nº 9.394/1996): Princípios, Dever do Estado, Níveis e Modalidades",
                "body_md": """A **Lei nº 9.394/1996 (LDB)** disciplina a educação escolar, que se desenvolve, predominantemente, por meio do ensino, em instituições próprias, vinculando-se ao **mundo do trabalho e à prática social** (art. 1º, §§ 1º e 2º).

### Princípios do Ensino (Art. 3º) e Dever do Estado (Art. 4º)
- **Art. 3º:** Reproduz os princípios do art. 206 da CF/88 e acrescenta pontos muito cobrados em prova:
  - Respeito à liberdade e apreço à **tolerância** (inc. IV);
  - Valorização da **experiência extra-escolar** (inc. X);
  - Vinculação entre a educação escolar, o **trabalho e as práticas sociais** (inc. XI);
  - Consideração com a **diversidade étnico-racial** (inc. XII);
  - Garantia do direito à educação e à **aprendizagem ao longo da vida** (inc. XIII);
  - Respeito à **diversidade humana, linguística, cultural e identitária das pessoas surdas, surdo-cegas e com deficiência auditiva** (inc. XIV — incluído pela Lei nº 14.191/2021).
- **Art. 4º (Dever do Estado):**
  - **Educação básica obrigatória e gratuita dos 4 aos 17 anos**, organizada em: **a)** pré-escola; **b)** ensino fundamental; **c)** ensino médio (inc. I);
  - Educação infantil gratuita às crianças de **até 5 anos** (inc. II);
  - Atendimento educacional especializado gratuito aos educandos com deficiência, transtornos globais do desenvolvimento e altas habilidades/superdotação, **transversal a todos os níveis, etapas e modalidades**, preferencialmente na rede regular (inc. III);
  - Educação digital, com garantia de conectividade de todas as instituições públicas de educação básica e superior à internet em alta velocidade (inc. XII — incluído pela Lei nº 14.533/2023).

### Composição dos Níveis Escolares (Art. 21) — Atenção Máxima!
A educação escolar compõe-se de apenas **2 (dois) NÍVEIS**:
1. **Educação Básica**, formada por **3 etapas**:
   - **Educação Infantil** (creche: até 3 anos; pré-escola: 4 e 5 anos — art. 30);
   - **Ensino Fundamental** (obrigatório, duração de **9 anos**, iniciando-se aos **6 anos** — art. 32);
   - **Ensino Médio** (etapa final da educação básica, duração mínima de **3 anos** — art. 35).
2. **Educação Superior**.

### Modalidades de Educação na LDB
As modalidades perpassam os níveis e etapas (não são "níveis"!):
- Educação de Jovens e Adultos (**EJA** — arts. 37–38: exames supletivos a partir de **15 anos** para fundamental e **18 anos** para médio);
- **Educação Profissional e Tecnológica — EPT** (arts. 39–42);
- **Educação Especial** (arts. 58–60);
- **Educação Bilíngue de Surdos** (arts. 60-A e 60-B — incluída pela Lei nº 14.191/2021);
- **Educação a Distância — EaD** (art. 80); Educação do Campo, Escolar Indígena e Quilombola.""",
                "fundatec_trap": "Clássico da FUNDATEC na LDB: confundir NÍVEIS (apenas 2: Educação Básica e Educação Superior — art. 21), ETAPAS da Educação Básica (3: Infantil, Fundamental e Médio) e MODALIDADES (EPT, EJA, Especial, EaD, Bilíngue de Surdos). Se a alternativa disser que a Educação Profissional ou a Educação Especial é um 'nível escolar', está ERRADA!",
            },
            {
                "id": "ldb-ept-educacao-superior",
                "heading": "4. Educação Profissional e Tecnológica (Arts. 39–42) e Educação Superior (Arts. 43–57)",
                "body_md": """Os **arts. 39 a 57 da LDB** tratam diretamente das duas grandes frentes de atuação do IFFar: a Educação Profissional e Tecnológica (EPT) e a Educação Superior.

### Educação Profissional e Tecnológica — EPT (Arts. 39 a 42)
- **Integração (art. 39):** A EPT integra-se aos diferentes níveis e modalidades de educação e às dimensões do trabalho, da ciência e da tecnologia.
- **Cursos abrangidos (art. 39, § 2º):**
  1. De **formação inicial e continuada** ou qualificação profissional (FIC);
  2. De **educação profissional técnica de nível médio**;
  3. De **educação profissional tecnológica de graduação e pós-graduação**.
- **Articulação com o Ensino Médio (art. 36-C):** A educação profissional técnica de nível médio articulada pode ser desenvolvida de duas formas:
  - **Integrada:** oferecida somente a quem já concluiu o ensino fundamental, na **mesma instituição** de ensino, com **matrícula única** para cada aluno;
  - **Concomitante:** oferecida a quem ingresse no ensino médio ou já o esteja cursando, efetuando-se **matrículas distintas** para cada curso (na mesma instituição, em instituições distintas ou mediante convênios).
  - *(Existe ainda a forma **Subsequente**, art. 36-B, II: oferecida a quem já concluiu o ensino médio).*
- **Art. 40:** A educação profissional será desenvolvida em articulação com o ensino regular ou por diferentes estratégias de educação continuada, em instituições especializadas ou no ambiente de trabalho.
- **Certificação de Saberes (art. 41):** O conhecimento adquirido na educação profissional e tecnológica, **inclusive no trabalho**, poderá ser objeto de **avaliação, reconhecimento e certificação** para prosseguimento ou conclusão de estudos.

### Educação Superior na LDB (Arts. 43 a 57)
- **Cursos e Programas Abrangidos (art. 44):**
  1. Cursos **sequenciais** por campo de saber;
  2. De **graduação** (abertos a quem concluiu o ensino médio ou equivalente e foi classificado em processo seletivo);
  3. De **pós-graduação** (mestrado, doutorado, especialização, aperfeiçoamento e outros);
  4. De **extensão**.
- **Ano letivo regular (art. 47):** Independentemente do ano civil, tem no mínimo **200 (duzentos) dias** de trabalho acadêmico efetivo, **excluído o tempo reservado aos exames finais**, quando houver. *(§ 2º: alunos com extraordinário aproveitamento nos estudos, demonstrado por provas e outros instrumentos perante banca examinadora especial, podem ter abreviada a duração dos cursos).*
- **Registro de Diplomas (art. 48):** Diplomas de cursos superiores reconhecidos, quando registrados, terão **validade nacional**. As universidades (e IFs equiparados) registram seus próprios diplomas; diplomas expedidos por universidades estrangeiras de graduação são revalidados por universidades **públicas** que tenham curso do mesmo nível e área (mestrado/doutorado: reconhecidos por universidades com pós-graduação reconhecida e avaliada).
- **Autonomia Universitária (art. 53) e Gestão Democrática (art. 56):** Nas instituições **públicas** de educação superior, a gestão democrática assegura a existência de órgãos colegiados deliberativos, nos quais os **docentes ocuparão 70% (setenta por cento)** dos assentos em cada órgão colegiado e comissão *(atenção: nos **Institutos Federais**, aplica-se a regra especial de paridade do art. 10 da Lei 11.892/2008!)*.
- **Carga horária mínima docente na Educação Superior Pública (art. 57):** O professor ficará obrigado ao **mínimo de 8 (oito) horas semanais de aulas**.""",
                "fundatec_trap": "Atenção redobrada em 3 pontos da LDB: (1) No art. 47, os 200 dias letivos na Educação Superior EXCLUEM o tempo reservado aos exames finais (a banca troca por 'incluindo exames finais'); (2) Conhecimento adquirido NO TRABALHO pode sim ser avaliado, reconhecido e certificado (art. 41); (3) Na forma INTEGRADA há matrícula ÚNICA na mesma instituição, enquanto na CONCOMITANTE há matrículas DISTINTAS (art. 36-C)!",
            },
        ],
        "quick_review": [
            "Lei 9.784/99 aplica-se à Adm. Pública Federal direta/indireta e aos Poderes Legislativo e Judiciário da União em função administrativa (art. 1º, § 1º).",
            "Art. 13 (CE-NO-RA — Vedações à delegação): Competência Exclusiva, atos NOrmativos e decisão de Recursos Administrativos. Delegação dispensa hierarquia; Avocação exige hierarquia.",
            "Impedimento (art. 18 — objetivo; omissão = falta grave) × Suspeição (art. 20 — amizade íntima ou inimizade notória até 3º grau).",
            "Prazos Lei 9.784/99: regra geral 5 dias; intimação 3 dias úteis; parecer 15 dias; recurso 10 dias (máx. 3 instâncias, sem efeito suspensivo em regra); decisão 30+30 dias; decadência para anular atos favoráveis = 5 anos (salvo má-fé).",
            "Recurso administrativo admite reformatio in pejus (art. 64, § único, após ciência); Revisão NÃO admite agravamento (art. 65, § único).",
            "LDB (art. 21): apenas 2 NÍVEIS (Educação Básica e Educação Superior); Educação Básica tem 3 etapas (Infantil até 5 anos, Fundamental 9 anos, Médio mín. 3 anos); obrigatória e gratuita dos 4 aos 17 anos.",
            "LDB EPT (arts. 36-C e 39–42): Integrada = matrícula única na mesma instituição; Concomitante = matrículas distintas; Subsequente = após ensino médio; saberes do trabalho podem ser reconhecidos e certificados (art. 41).",
            "LDB Educação Superior (arts. 44, 47, 57): abrange sequenciais, graduação, pós-graduação e extensão; ano letivo mínimo de 200 dias EXCLUÍDOS os exames finais; docente em instituição pública tem mínimo de 8 horas semanais de aula.",
        ],
    },
    # =========================================================================
    # MÓDULO LEG-06 — NORMAS INSTITUCIONAIS DO IFFar (PDI & REGIMENTO GERAL)
    # =========================================================================
    {
        "id": "leg-06",
        "discipline": "legislacao",
        "discipline_label": "Legislação",
        "order": 6,
        "title": "Normas Institucionais do IFFar: PDI 2019–2026 e Regimento Geral (CONSUP nº 022/2016)",
        "subtitle": "Perfil institucional, identidade estratégica (Missão, Visão, Valores), estrutura multicampi, órgãos colegiados, Reitoria, Pró-Reitorias e Diretorias-Gerais.",
        "priority": "Média",
        "estimated_minutes": 40,
        "edital_items": [
            "Plano de Desenvolvimento Institucional (PDI) 2019–2026 do Instituto Federal Farroupilha (IFFar)",
            "Regimento Geral do Instituto Federal Farroupilha — Resolução CONSUP nº 022/2016",
        ],
        "sections": [
            {
                "id": "iffar-perfil-multicampi",
                "heading": "1. Perfil Institucional, Histórico e Estrutura Multicampi do IFFar (PDI 2019–2026)",
                "body_md": """O **Instituto Federal de Educação, Ciência e Tecnologia Farroupilha (IFFar)** é uma autarquia federal criada pela **Lei nº 11.892, de 29 de dezembro de 2008**, vinculada ao Ministério da Educação (MEC), com natureza **pluricurricular e multicampi**, voltada à oferta de educação profissional, científica e tecnológica pública e gratuita no estado do **Rio Grande do Sul**.

### Origem Histórica e Sede da Reitoria
- **Instituições integradoras originais (art. 5º, XXIX, Lei 11.892/08):** O IFFar nasceu a partir da integração do **Centro Federal de Educação Tecnológica de São Vicente do Sul (CEFET-SVS)**, da **Escola Agrotécnica Federal de Alegrete (EAFA)** e da **Unidade de Ensino Descentralizada (UNED) de Júlio de Castilhos**.
- **Sede e Foro:** A **Reitoria** do IFFar está sediada no município de **Santa Maria/RS**, cidade que também concentra a aplicação das provas do Edital nº 406/2026.

### Estrutura Territorial Multicampi (PDI 2019–2026 e Expansão no Edital nº 406/2026)
O IFFar atua de forma capilarizada nas regiões Central, Fronteira Oeste, Missões, Noroeste e Campanha do Rio Grande do Sul:

| Categoria de Unidade | Municípios / Unidades do IFFar |
|---|---|
| **Administração Central** | **Reitoria** (sediada em Santa Maria/RS). |
| **Campi Consolidados (11 unidades)** | **Alegrete**, **Frederico Westphalen**, **Jaguari**, **Júlio de Castilhos**, **Panambi**, **Santa Rosa**, **Santo Augusto**, **Santo Ângelo**, **São Borja**, **São Vicente do Sul** e **Uruguaiana** *(originalmente Campus Avançado elevado à consolidação institucional)*. |
| **Campi em Implantação / Expansão (citados no Edital nº 406/2026 e expansão do PDI)** | **Caçapava do Sul**, **Santa Maria**, **Santiago** *(originado como Centro de Referência vinculado a Jaguari e transformado em campus pleno)* e **São Luiz Gonzaga**. |
| **Outras Unidades de Capilaridade** | Centros de Referência (como São Gabriel) e Polos de Educação a Distância (EaD) em municípios parceiros. |

### Finalidade do PDI (Plano de Desenvolvimento Institucional 2019–2026)
- O **PDI** é o instrumento de **planejamento e gestão estratégica** que identifica a instituição quanto à sua filosofia de trabalho, missão, diretrizes pedagógicas, estrutura organizacional, projeto pedagógico institucional (PPI), política de gestão de pessoas, infraestrutura física/tecnológica e plano de metas para o horizonte de **2019 a 2026**.
- Foi construído de forma **participativa e democrática**, envolvendo os segmentos da comunidade acadêmica (docentes, técnico-administrativos e estudantes) e a comunidade externa.""",
                "fundatec_trap": "Atenção à geografia institucional do IFFar: (1) a Reitoria fica em SANTA MARIA/RS (não em São Vicente do Sul nem em Porto Alegre!); (2) não confunda os campi do IFFar com os do IFRS (Porto Alegre, Bento Gonçalves, Caxias do Sul, Canoas) ou do IFSul (Pelotas, Bagé, Sapucaia do Sul, Venâncio Aires) — a FUNDATEC costuma colocar campi do IFRS/IFSul nas alternativas para pegar candidatos desatentos!",
            },
            {
                "id": "iffar-missao-visao-valores",
                "heading": "2. Identidade Institucional no PDI 2019–2026: Missão, Visão e Valores",
                "body_md": """Em provas da FUNDATEC sobre o PDI de Institutos Federais, a banca costuma transcrever literalmente trechos da **Missão**, da **Visão** e dos **Valores** — ou trocar uma frase da Missão pela Visão para testar a leitura atenta do candidato.

### Missão do IFFar (PDI 2019–2026)
> *"Promover a educação profissional, científica e tecnológica, pública e gratuita, por meio do ensino, pesquisa e extensão, com foco na formação integral do cidadão e no desenvolvimento sustentável."*

- **Elementos-chave da Missão:** educação profissional, científica e tecnológica + **pública e gratuita** + tripé **ensino, pesquisa e extensão** + **formação integral do cidadão** + **desenvolvimento sustentável**.

### Visão do IFFar (PDI 2019–2026)
> *"Ser excelência na formação de técnicos de nível médio, professores para a educação básica e demais profissionais de nível superior, por meio da interação entre ensino, pesquisa, extensão e inovação."*

- **Elementos-chave da Visão:** **ser excelência** (meta futura!) + formação de **técnicos de nível médio**, **professores para a educação básica** e **demais profissionais de nível superior** + interação entre ensino, pesquisa, extensão e **inovação**.

### Os 8 Valores Institucionais do IFFar (PDI 2019–2026)

| # | Valor Institucional | Significado Prático na Rotina do Servidor |
|---|---|---|
| 1 | **Ética** | Conduta íntegra, honesta e alinhada ao interesse público em todas as relações. |
| 2 | **Solidariedade** | Cooperação mútua, empatia e atuação voltada à redução das desigualdades sociais. |
| 3 | **Responsabilidade social, ambiental e econômica** | Compromisso com o desenvolvimento sustentável nas três dimensões (social, ambiental e econômica). |
| 4 | **Comprometimento** | Dedicação às finalidades educativas, metas do PDI e qualidade do serviço público. |
| 5 | **Transparência** | Publicidade, clareza na prestação de contas e acesso às informações institucionais. |
| 6 | **Respeito** | Valorização da dignidade humana, da diversidade e da convivência democrática. |
| 7 | **Gestão democrática** | Participação efetiva dos segmentos (docentes, TAEs, discentes e sociedade) nos colegiados e decisões. |
| 8 | **Inovação** | Busca contínua por soluções criativas, científicas e tecnológicas para a educação e a sociedade. |""",
                "fundatec_trap": "Dica infalível para diferenciar Missão de Visão na prova: MISSÃO começa com o verbo 'Promover...' (o que o IFFar FAZ hoje: educação pública e gratuita, formação integral, desenvolvimento sustentável); VISÃO começa com 'Ser excelência...' (o que o IFFar ALMEJA ser: excelência na formação de técnicos, professores e nível superior, acrescentando a palavra INOVAÇÃO ao tripé!).",
            },
            {
                "id": "iffar-regimento-colegiados",
                "heading": "3. Regimento Geral (Resolução CONSUP nº 022/2016): Órgãos Colegiados Superiores e de Apoio",
                "body_md": """Aprovado pela **Resolução CONSUP nº 022/2016** (de 24 de maio de 2016), o **Regimento Geral do IFFar** complementa o Estatuto da instituição e disciplina a estrutura organizacional, o funcionamento e as competências dos órgãos colegiados, executivos e de assessoramento nos planos administrativo, econômico e didático-pedagógico.

### Órgãos Colegiados Superiores

| Órgão | Natureza | Papel e Composição no Regimento Geral |
|---|---|---|
| **Conselho Superior (CONSUP)** | **Órgão MÁXIMO**, de caráter **consultivo e deliberativo** | Presidido pelo(a) Reitor(a). Aprova diretrizes, o PDI, o Estatuto/Regimento Geral, a criação/extinção de cursos, o orçamento anual, a prestação de contas e as normas gerais da instituição. Composto por representantes dos docentes, TAEs, estudantes (paridade interna), egressos, sociedade civil, MEC, Diretores-Gerais e ex-reitores, conforme Estatuto/Regimento. |
| **Colégio de Dirigentes (CD / CODIR)** | Órgão de caráter **consultivo** *(apoio ao processo decisório da Reitoria)* | Presidido pelo(a) Reitor(a) e integrado pelos(as) Pró-Reitores(as) e pelos(as) Diretores(as)-Gerais dos *campi*. Aprecia e recomenda sobre políticas institucionais, distribuição orçamentária, calendário e normas antes de deliberação do CONSUP ou decisão da Reitoria. |

### Colegiados Especializados, Locais e Comissões de Assessoramento
O Regimento Geral (Resolução CONSUP nº 022/2016) e os regimentos específicos aprovados pelo CONSUP consolidam o modelo de gestão participativa por meio de instâncias especializadas:
- **Conselhos/Colegiados de Campus:** Órgãos colegiados locais de caráter consultivo e/ou deliberativo no âmbito de cada *campus*, presididos pelo respectivo Diretor-Geral, assegurando a participação da comunidade local.
- **Órgãos/Comissões de Assessoramento e Controle:**
  - **Comissão Própria de Avaliação (CPA):** responsável pela condução dos processos de autoavaliação institucional (SINAES);
  - **Comissão Interna de Supervisão do PCCTAE (CIS):** acompanha e fiscaliza a aplicação do Plano de Carreira TAE (Lei nº 11.091/2005);
  - **Comissão Permanente de Pessoal Docente (CPPD):** assessora assuntos relativos à carreira docente;
  - **Comissão de Ética:** orienta e apura desvios éticos nos termos do Decreto nº 1.171/1994;
  - **Ouvidoria, Auditoria Interna (AUDIN) e Procuradoria Federal (PF/IFFar):** órgãos vinculados à Reitoria/CONSUP voltados ao controle interno, atendimento ao cidadão e assessoramento jurídico.""",
                "fundatec_trap": "A FUNDATEC adora afirmar que o Colégio de Dirigentes (CD) é 'o órgão máximo deliberativo do IFFar' ou que 'aprova o PDI e extingue cursos' — ERRADO! Quem tem caráter consultivo e DELIBERATIVO e é o órgão máximo da instituição é o CONSUP (Conselho Superior). O Colégio de Dirigentes é estritamente CONSULTIVO e de apoio decisório à Reitoria!",
            },
            {
                "id": "iffar-reitoria-proreitorias-campi",
                "heading": "4. Reitoria, Pró-Reitorias, Espelhamento e Diretorias-Gerais de Campus",
                "body_md": """A administração executiva do IFFar organiza-se em torno da **Reitoria** (administração central) e das **Diretorias-Gerais dos *Campi*** (administração descentralizada), adotando o princípio do **espelhamento estrutural** entre as Pró-Reitorias e as diretorias correspondentes nos *campi*.

### A Reitoria e as 5 Pró-Reitorias do IFFar (Resolução CONSUP nº 022/2016)
A **Reitoria** é o órgão executivo central que administra, coordena e supervisiona todas as atividades do IFFar, composta pelo **Gabinete do(a) Reitor(a)**, órgãos de assessoramento/controle e **5 (cinco) Pró-Reitorias** (limite legal do art. 11 da Lei nº 11.892/2008):

| Sigla | Pró-Reitoria | Principais Competências Institucionais |
|---|---|---|
| **PROAD** | **Pró-Reitoria de Administração** | Planejamento, execução, controle e avaliação da **gestão orçamentária e financeira**, patrimônio, compras, licitações, contratos, infraestrutura física e apoio logístico. |
| **PRODIN** | **Pró-Reitoria de Desenvolvimento Institucional** | Planejamento estratégico (**PDI**), integração Reitoria–*campi*, **gestão de pessoas** (servidores), **Tecnologia da Informação e Comunicação (TIC)**, governança e desenvolvimento organizacional. *(Atenção: área central de vínculo da TI!)* |
| **PROEN** | **Pró-Reitoria de Ensino** | Formulação, coordenação e acompanhamento das **políticas de ensino**, organização didático-pedagógica, processos seletivos, assistência estudantil e modalidades de oferta (incluindo EaD). |
| **PROEX** | **Pró-Reitoria de Extensão** | Articulação entre o IFFar e a sociedade por meio de programas, projetos e eventos extensionistas, **estágios**, acompanhamento de egressos e ações culturais/sociais. |
| **PROPI** | **Pró-Reitoria de Pesquisa, Pós-Graduação e Inovação** | Estímulo, coordenação e fomento às políticas de **pesquisa científica e tecnológica**, **pós-graduação** (*lato* e *stricto sensu*), propriedade intelectual, **inovação** e empreendedorismo. |

### Diretorias-Gerais de Campus e Descentralização
- Cada *campus* é dirigido por um(a) **Diretor(a)-Geral**, nomeado(a) pelo(a) Reitor(a) após consulta à comunidade local (mandato de 4 anos, permitida 1 recondução), responsável por administrar, planejar, coordenar e executar as políticas institucionais na sua unidade, em consonância com o PDI, o Estatuto e o Regimento Geral.
- **Princípio do Espelhamento:** Nos *campi*, a estrutura administrativa espelha as áreas finalísticas e meio da Reitoria (ex.: Diretoria de Ensino, Diretoria de Administração, Diretoria de Pesquisa/Extensão/Produção e setores de Gestão de Pessoas e TI), garantindo unidade política com autonomia operacional descentralizada.
- **Disposições Gerais do Regimento:** O Regimento Geral disciplina ainda a organização acadêmica (cursos, calendário, regimes didáticos), a comunidade acadêmica (direitos, deveres e regime disciplinar discente/funcional) e remete os detalhamentos específicos de órgãos colegiados e setores aos respectivos regimentos internos aprovados pelo CONSUP.""",
                "fundatec_trap": "Fique atento às atribuições das 5 Pró-Reitorias do IFFar! Uma pegadinha sob medida para o cargo de Analista de TI é perguntar a qual Pró-Reitoria estão historicamente associadas a Tecnologia da Informação, a Gestão de Pessoas e o Planejamento Estratégico (PDI) na macroestrutura do Regimento Geral (Res. CONSUP 022/2016): é a PRODIN (Pró-Reitoria de Desenvolvimento Institucional), e NÃO a PROAD (que cuida de orçamento, finanças, patrimônio, licitações e contratos)!",
            },
        ],
        "quick_review": [
            "O IFFar foi criado pela Lei nº 11.892/2008 a partir da integração do CEFET-SVS, EAF-Alegrete e UNED Júlio de Castilhos; sua Reitoria fica em Santa Maria/RS.",
            "Campi consolidados (11): Alegrete, Frederico Westphalen, Jaguari, Júlio de Castilhos, Panambi, Santa Rosa, Santo Augusto, Santo Ângelo, São Borja, São Vicente do Sul e Uruguaiana — além das unidades de expansão citadas no edital (Caçapava do Sul, Santa Maria, Santiago e São Luiz Gonzaga).",
            "Missão (PDI 2019–2026): 'Promover a educação profissional, científica e tecnológica, pública e gratuita, por meio do ensino, pesquisa e extensão, com foco na formação integral do cidadão e no desenvolvimento sustentável.'",
            "Visão (PDI 2019–2026): 'Ser excelência na formação de técnicos de nível médio, professores para a educação básica e demais profissionais de nível superior, por meio da interação entre ensino, pesquisa, extensão e inovação.'",
            "8 Valores do PDI 2019–2026: Ética; Solidariedade; Responsabilidade social, ambiental e econômica; Comprometimento; Transparência; Respeito; Gestão democrática; Inovação.",
            "Regimento Geral (Resolução CONSUP nº 022/2016): CONSUP = órgão máximo, consultivo e DELIBERATIVO; Colégio de Dirigentes (CD/CODIR) = órgão CONSULTIVO de apoio à Reitoria.",
            "As 5 Pró-Reitorias do IFFar: PROAD (Administração/orçamento/licitações), PRODIN (Desenvolvimento Institucional/PDI/Gestão de Pessoas/TIC), PROEN (Ensino), PROEX (Extensão) e PROPI (Pesquisa, Pós-Graduação e Inovação).",
        ],
    },
]
