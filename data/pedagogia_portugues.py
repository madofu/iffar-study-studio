"""
Camada pedagógica facilitadora para Língua Portuguesa — Concurso IFFar Edital nº 406/2026 (FUNDATEC).

Exporta:
- GLOSSARIO_PORTUGUES: glossário em português claro para os termos gramaticais de cada módulo (pt-01 a pt-04).
- SECOES_PORTUGUES: explicação intuitiva ("em linguagem simples") e mini-pergunta de recordação ativa
  para cada uma das 20 seções (pt01-s1 a pt04-s5).
"""

from __future__ import annotations

from typing import Dict, List

GLOSSARIO_PORTUGUES: Dict[str, List[Dict[str, str]]] = {
    "pt-01": [
        {
            "term": "Anáfora",
            "pt": "Retomada de algo já dito",
            "meaning": "Palavra (geralmente pronome ou sinônimo) que aponta para trás para recuperar um termo já citado (ex.: 'O edital saiu; ele traz 10 vagas').",
        },
        {
            "term": "Catáfora",
            "pt": "Anúncio de algo que ainda vai aparecer",
            "meaning": "Termo que aponta para a frente, antecipando uma informação que será detalhada logo em seguida (ex.: 'Só peço isto: pontualidade').",
        },
        {
            "term": "Pressuposto",
            "pt": "Ideia implícita marcada por uma palavra",
            "meaning": "Informação oculta presa a um gatilho lexical da frase que continua verdadeira mesmo quando negamos a oração (ex.: 'Ele ainda mora aqui' → já morava antes).",
        },
        {
            "term": "Subentendido",
            "pt": "Insinuação que depende do contexto",
            "meaning": "Recado nas entrelinhas sem marca gramatical fixa, deduzido pela situação e que o falante pode negar depois (ex.: 'Que sala abafada...' → abra a janela).",
        },
        {
            "term": "Tipo Textual vs. Gênero Textual",
            "pt": "Modo de compor vs. formato real do cotidiano",
            "meaning": "Tipo é a sequência interna limitada (~5: narração, descrição, exposição, argumentação e injunção), enquanto gênero é o texto concreto de uso social (edital, ofício, crônica, notícia).",
        },
        {
            "term": "Operador Argumentativo",
            "pt": "Palavra que direciona a força do argumento",
            "meaning": "Conectivo ou advérbio que orienta qual conclusão prevalece na frase (ex.: em 'Choveu, mas fomos', o 'mas' faz vencer a ida).",
        },
        {
            "term": "Variação Diafásica vs. Diastrática",
            "pt": "Mudança por situação vs. mudança por grupo social",
            "meaning": "Diafásica ocorre quando a mesma pessoa troca o nível de formalidade conforme o ambiente; diastrática reflete escolaridade, profissão ou faixa etária (jargões e gírias).",
        },
    ],
    "pt-02": [
        {
            "term": "Fonema",
            "pt": "Som distinto pronunciado na palavra",
            "meaning": "Unidade sonora que efetivamente ouvimos, podendo diferir do total de letras (ex.: 'hoje' tem 4 letras, mas apenas 3 fonemas porque o 'h' é mudo).",
        },
        {
            "term": "Dígrafo",
            "pt": "Duas letras formando um único som",
            "meaning": "Par de letras que representa apenas um fonema, descontando -1 na contagem sonora (ex.: 'ch' em 'chave', 'rr' em 'carro' e 'am' em 'campo').",
        },
        {
            "term": "Dífono",
            "pt": "Uma única letra produzindo dois sons",
            "meaning": "Ocorre quando o 'x' soa como /ks/, somando +1 na contagem de fonemas em relação às letras (ex.: 'táxi' tem 4 letras e 5 fonemas).",
        },
        {
            "term": "Hiato",
            "pt": "Duas vogais juntas que se separam na sílaba",
            "meaning": "Encontro vocálico em que cada vogal fica em uma sílaba diferente, base para acentuar 'i' e 'u' tônicos sozinhos ou com 's' (ex.: 'sa-ú-de', 'pa-ís').",
        },
        {
            "term": "Parônimos",
            "pt": "Palavras muito parecidas, mas com sentidos distintos",
            "meaning": "Pares quase idênticos na escrita ou pronúncia que geram pegadinhas de vocabulário (ex.: 'ratificar' = confirmar; 'retificar' = corrigir).",
        },
        {
            "term": "Denotação vs. Conotação",
            "pt": "Sentido literal vs. sentido figurado",
            "meaning": "Denotação é o sentido exato do dicionário ('o coração bombeia sangue'), enquanto conotação é o sentido simbólico ou expressivo ('coração da diretoria').",
        },
        {
            "term": "Antítese vs. Paradoxo",
            "pt": "Opostos compatíveis vs. contradição lógica",
            "meaning": "Na antítese, ideias contrárias convivem sem absurdo ('uns avançam, outros recuam'); no paradoxo, opostos se anulam no mesmo ser ('silêncio ensurdecedor').",
        },
    ],
    "pt-03": [
        {
            "term": "Pronome Relativo",
            "pt": "Pronome que retoma um nome e liga orações",
            "meaning": "É o 'que' substituível por 'o qual / a qual', usado para retomar um termo anterior sem repeti-lo (ex.: 'O sistema que [= o qual] criamos').",
        },
        {
            "term": "Conjunção Integrante",
            "pt": "Ligação que transforma a oração seguinte em 'ISSO'",
            "meaning": "É o 'que' ou 'se' que introduz uma oração subordinada substantiva trocável por 'ISSO' (ex.: 'Confirmaram que a prova será cedo' = confirmaram ISSO).",
        },
        {
            "term": "Pronome Apassivador (PA)",
            "pt": "'SE' que cria voz passiva e força concordância",
            "meaning": "Aparece com verbo transitivo direto e obriga o verbo a concordar com o sujeito paciente (ex.: 'Publicaram-se os editais' = os editais foram publicados).",
        },
        {
            "term": "Índice de Indeterminação do Sujeito (IIS)",
            "pt": "'SE' que oculta quem age e trava o singular",
            "meaning": "Aparece com verbo com preposição obrigatória ou sem objeto direto, mantendo o verbo sempre na 3ª pessoa do singular (ex.: 'Precisa-se de técnicos').",
        },
        {
            "term": "Derivação Parassintética",
            "pt": "Prefixo e sufixo adicionados juntos e inseparáveis",
            "meaning": "Formação de palavra em que retirar o prefixo ou o sufixo gera uma forma inexistente (ex.: 'anoitecer' — não existem 'anoite' nem 'noitecer').",
        },
        {
            "term": "Voz Passiva Analítica",
            "pt": "Sujeito sofrendo a ação com 'ser + particípio'",
            "meaning": "Estrutura que coloca o alvo da ação como sujeito usando verbo auxiliar e particípio (ex.: 'O edital foi publicado pela reitoria').",
        },
        {
            "term": "Voz Passiva Sintética",
            "pt": "Voz passiva compacta feita com o 'SE'",
            "meaning": "Forma resumida da voz passiva composta por verbo na 3ª pessoa + 'se' apassivador + sujeito paciente (ex.: 'Publicaram-se os editais').",
        },
    ],
    "pt-04": [
        {
            "term": "Complemento Nominal (CN)",
            "pt": "Alvo com preposição que completa um nome",
            "meaning": "Termo preposicionado ligado a adjetivo, advérbio ou substantivo abstrato que indica quem SOFRE a ação (ex.: 'a aprovação do projeto' = o projeto é aprovado).",
        },
        {
            "term": "Adjunto Adnominal (AA)",
            "pt": "Característica, posse ou agente ligado ao substantivo",
            "meaning": "Termo que qualifica substantivo concreto ou indica quem PRATICA a ação de um substantivo abstrato (ex.: 'a avaliação dos técnicos' = os técnicos avaliam).",
        },
        {
            "term": "Conjunção Concessiva",
            "pt": "Conectivo de 'apesar disso' (quebra de expectativa)",
            "meaning": "Introduz um obstáculo que não impede a ação principal e exige verbo no subjuntivo (ex.: 'Embora / Conquanto chovesse, fomos à prova').",
        },
        {
            "term": "Regência Verbal",
            "pt": "Preposição exigida (ou dispensada) por cada verbo",
            "meaning": "Regra que define como o verbo se liga ao complemento conforme o sentido (ex.: 'assistir ao filme' = ver; 'implicar economia' = acarretar, sem 'em').",
        },
        {
            "term": "Crase",
            "pt": "Encontro da preposição 'a' com o artigo 'a'",
            "meaning": "Fusão marcada pelo acento grave ('à') quando o termo anterior pede preposição 'a' e a palavra feminina aceita artigo 'a' (ex.: 'obedeceu à norma' → 'ao edital').",
        },
        {
            "term": "Próclise / Ênclise / Mesóclise",
            "pt": "Pronome antes, depois ou no meio do verbo",
            "meaning": "Posição dos pronomes oblíquos átonos: antes por palavra atrativa ('não se faz'), depois do verbo ('faz-se') ou no meio do futuro sem atração ('far-se-á').",
        },
        {
            "term": "Aposto Explicativo",
            "pt": "Etiqueta entre vírgulas que esclarece um termo",
            "meaning": "Segmento de valor substantivo que explica ou identifica o termo anterior, sempre isolado por vírgulas ou travessões (ex.: 'Santa Maria, sede do IFFar, receberá a prova').",
        },
        {
            "term": "Oração Adjetiva Restritiva vs. Explicativa",
            "pt": "Filtra parte do grupo (sem vírgula) vs. inclui todos (com vírgulas)",
            "meaning": "Sem vírgulas, seleciona um subconjunto ('Os alunos que estudaram passaram'); com vírgulas, estende a característica a todos ('Os alunos, que estudaram, passaram').",
        },
    ],
}

SECOES_PORTUGUES: Dict[str, Dict] = {
    # =========================================================================
    # PT-01
    # =========================================================================
    "pt01-s1": {
        "easy_explanation": (
            "Use a regra do dedo no texto: se o enunciado pede o que o autor afirma (compreensão), "
            "a resposta precisa estar dita lá mesmo com outras palavras; se pede o que se infere "
            "(interpretação), a conclusão deve sair direto das pistas sem inventar histórias extras. "
            "Desconfie na hora de alternativas com extremos ('sempre', 'nunca', 'apenas', 'todos') que não "
            "aparecem no texto — quase sempre são extrapolações. Para separar fato de opinião, procure "
            "termômetros de juízo de valor ('lamentável', 'imprescindível', 'absurdo'): se há avaliação subjetiva, é opinião."
        ),
        "check_question": {
            "prompt": "A frase 'O portal registrou 4.200 acessos ontem, um resultado lamentavelmente baixo para a campanha' apresenta apenas fato, apenas opinião ou ambos?",
            "answer": "Ambos: 'registrou 4.200 acessos ontem' é um fato verificável por dados, enquanto 'lamentavelmente baixo' é uma opinião marcada por modalizadores avaliativos.",
        },
    },
    "pt01-s2": {
        "easy_explanation": (
            "Para nunca confundir pressuposto com subentendido, aplique o teste do 'NÃO': coloque a frase "
            "na forma negativa e veja se a ideia escondida sobrevive. Se continuar verdadeira (porque está "
            "presa a um gatilho como 'ainda', 'já', 'deixou de' ou 'novamente'), é pressuposto; se depender "
            "só do contexto e o falante puder recuar dizendo 'eu não disse isso', é subentendido. "
            "Na intertextualidade, lembre o contraste rápido: paráfrase preserva a ideia original com outras palavras; "
            "paródia subverte ou ironiza o texto-fonte."
        ),
        "check_question": {
            "prompt": "Em 'O setor deixou de atrasar os relatórios', a informação de que antes havia atrasos é pressuposto ou subentendido?",
            "answer": "Pressuposto, pois está ancorada no verbo-gatilho 'deixou de' e resiste ao teste da negação ('não deixou de atrasar' ainda pressupõe que atrasava antes).",
        },
    },
    "pt01-s3": {
        "easy_explanation": (
            "Enxergue 'tipo textual' como os 5 modos básicos de construir texto (narrar, descrever, expor, "
            "argumentar e instruir) e 'gênero textual' como os formatos concretos do cotidiano (edital, ofício, "
            "crônica, notícia, manual). Um mesmo gênero mistura vários tipos, mas a prova cobra o tipo predominante "
            "que cumpre a finalidade principal. Viu verbos de orientação/ordem no imperativo? Injunção. "
            "Defendeu tese para convencer? Dissertação argumentativa. Apenas explicou sem defender lado? Exposição."
        ),
        "check_question": {
            "prompt": "Um manual de instalação com comandos como 'Acesse o painel, copie a chave e reinicie o serviço' representa qual gênero e qual tipo textual predominante?",
            "answer": "Gênero: manual técnico/de instruções (formato concreto); tipo textual predominante: injuntivo (instrucional), marcado pelos verbos no imperativo.",
        },
    },
    "pt01-s4": {
        "easy_explanation": (
            "Guarde os demonstrativos como setas: 'ISTO/ESTE' aponta para a frente (catáfora) ou retoma o "
            "último termo citado numa dupla; 'ISSO/ESSE' aponta para trás (anáfora); 'AQUELE' busca o termo "
            "mais distante (o primeiro citado). Nunca chute o substantivo mais perto nas questões de referência: "
            "substitua o pronome pelo termo candidato dentro da frase e confira concordância e sentido lógico. "
            "Nos operadores de oposição ('X, mas Y' ou 'Embora X, Y'), quem ganha a briga argumentativa é sempre Y."
        ),
        "check_question": {
            "prompt": "Em 'O edital avalia Português e Legislação: esta vale 30 pontos; aquele, 20', quais disciplinas são retomadas por 'esta' e 'aquele'?",
            "answer": "'Esta' retoma o elemento mais próximo citado por último (Legislação), e 'aquele' retoma o elemento mais distante citado primeiro (Português).",
        },
    },
    "pt01-s5": {
        "easy_explanation": (
            "Pense na coesão como os conectores visíveis na superfície e na coerência como a lógica que faz o "
            "texto ter sentido — um texto pode ter conectivos corretos e ainda assim ser incoerente se se contradisser. "
            "Para as variações linguísticas, use os radicais como atalho: TÓPICA = lugar/região; STRÁTICA = estrato "
            "social ou profissão; FÁSICA = fase/situação (o mesmo falante alternando formal e informal); "
            "CRÔNICA = tempo histórico; MÉSICA = meio (fala vs. escrita)."
        ),
        "check_question": {
            "prompt": "Quando a mesma analista redige um ofício formal ao reitor e logo depois conversa com gírias no grupo de amigos, ocorre variação diastrática ou diafásica?",
            "answer": "Variação diafásica (situacional/estilística), pois o mesmo falante adaptou o registro ao grau de formalidade de cada situação.",
        },
    },
    # =========================================================================
    # PT-02
    # =========================================================================
    "pt02-s1": {
        "easy_explanation": (
            "Para contar fonemas rápido e sem errar, parta do número de letras e faça três ajustes: subtraia 1 "
            "para 'h' inicial, subtraia 1 para cada dígrafo (consonantal ou vogal + m/n travando sílaba) e some 1 "
            "para cada 'x' com som de /ks/. Em 'qu' e 'gu', pronuncie a palavra: se o 'u' for ouvido ('tranquilo', "
            "'água'), NÃO é dígrafo; só é dígrafo quando o 'u' fica mudo ('guerra', 'queijo'). Atenção ao final de "
            "palavra: '-am' e '-em' finais ('cantam', 'também') formam ditongo nasal (2 sons), não dígrafo!"
        ),
        "check_question": {
            "prompt": "Quantas letras e quantos fonemas existem na palavra 'complexo'?",
            "answer": "8 letras e 8 fonemas: o dígrafo vocálico 'om' subtrai 1 fonema (-1), mas o dífono 'x' (/ks/) soma 1 fonema (+1), deixando a contagem empatada.",
        },
    },
    "pt02-s2": {
        "easy_explanation": (
            "Nas questões de 'mesma regra de acentuação', separe a sílaba tônica e jamais misture grupos: "
            "'país' e 'saúde' pertencem à regra do hiato, nunca às oxítonas ou paroxítonas comuns. "
            "Para o Novo Acordo, lembre o bloco que PERDEU o acento: ditongos abertos em paroxítonas ('ideia', "
            "'heroico'), vogais dobradas ('voo', 'leem', 'veem'), 'i/u' após ditongo em paroxítonas ('feiura') e trema. "
            "E decore a pegadinha clássica: 'hífen' tem acento (termina em -n), mas 'hifens' e 'itens' não têm (-ens)."
        ),
        "check_question": {
            "prompt": "'Café' e 'país' seguem a mesma regra de acentuação? E o plural 'hifens' leva acento?",
            "answer": "Não: 'café' é oxítona terminada em 'e', enquanto 'país' segue a regra do hiato ('i' tônico com 's'). Já 'hifens' não tem acento porque paroxítonas em '-ens' não são acentuadas.",
        },
    },
    "pt02-s3": {
        "easy_explanation": (
            "Trate o hífen nos prefixos como polos de ímã: letras IGUAIS se repelem e pedem hífen ('micro-ondas', "
            "'anti-inflamatório'), enquanto vogais DIFERENTES se atraem e juntam sem hífen ('autoestima', "
            "'infraestrutura'). Quando o prefixo acaba em vogal e a palavra seguinte começa com 'r' ou 's', junte "
            "tudo e dobre a letra ('antirracismo', 'contrassenha'). Por fim, memorize os dois casos fixos: "
            "'pré-/pós-/pró-/ex-/vice-/recém-' SEMPRE levam hífen, e 'co-' junta quase tudo, inclusive engolindo o 'h'."
        ),
        "check_question": {
            "prompt": "Qual é a grafia correta pós-Acordo Ortográfico para as três palavras: 'auto-escola / autoescola', 'microondas / micro-ondas' e 'anti-social / antissocial'?",
            "answer": "'Autoescola' (vogais diferentes juntam), 'micro-ondas' (vogais iguais pedem hífen) e 'antissocial' (vogal + s junta e dobra para 'ss').",
        },
    },
    "pt02-s4": {
        "easy_explanation": (
            "Mate os 4 porquês trocando por equivalentes simples: cabe 'pois' → 'porque'; tem artigo ou pronome "
            "antes ('o/um/este') → 'porquê'; está no final da frase/antes de ponto → 'por quê'; é pergunta ou "
            "aceita troca por 'pelo qual' → 'por que'. Na ortografia de '-isar/-izar', olhe para a palavra original: "
            "se ela já tem 's' ('análise'), fica com 's' ('analisar'); se não tem ('atual'), vai com 'z' ('atualizar'). "
            "Nos parônimos, use pistas sonoras: rEtificar = corrIgir; rAtificar = confirmAr; infRingir = violar; infLigir = apLicar pena."
        ),
        "check_question": {
            "prompt": "Preencha corretamente: 'A banca precisou (...) (ratificar/retificar) um erro do edital, mas não explicou (...) (por que/porque/por quê) o prazo atrasou.'",
            "answer": "'Retificar' (corrigir um erro) e 'por que' (pergunta indireta equivalente a 'por qual motivo').",
        },
    },
    "pt02-s5": {
        "easy_explanation": (
            "Para distinguir denotação de conotação, use as iniciais: D de Dicionário (sentido literal e real) "
            "vs. C de Criativo (sentido figurado). Nas figuras de linguagem, aplique cortes diretos: tem conectivo "
            "('como', 'tal qual')? Comparação; comparou sem conectivo? Metáfora; trocou autor pela obra ou parte "
            "pelo todo? Metonímia. Entre antítese e paradoxo, teste a lógica: 'dia e noite' coexistem normalmente "
            "(antítese); 'silêncio ensurdecedor' é uma contradição no mesmo objeto (paradoxo)."
        ),
        "check_question": {
            "prompt": "Identifique as figuras em: (1) 'Li Bechara no fim de semana' e (2) 'Um silêncio ensurdecedor tomou a sala'.",
            "answer": "(1) Metonímia (substituição da obra pelo autor: leu o livro de Bechara); (2) Paradoxo/oxímoro (contradição lógica simultânea aplicada ao mesmo termo).",
        },
    },
    # =========================================================================
    # PT-03
    # =========================================================================
    "pt03-s1": {
        "easy_explanation": (
            "Em palavras que mudam de classe como 'meio' e 'bastante', faça a substituição rápida: se 'meio' "
            "equivale a 'um pouco', é advérbio e nunca vai para o feminino ('ela está meio cansada'); se 'bastante' "
            "equivale a 'muitos' antes de substantivo, varia para o plural ('bastantes provas'). Na dúvida entre "
            "'para eu' e 'para mim', lembre a regra prática: 'mim' nunca faz ação de verbo! Se houver um verbo "
            "no infinitivo executado por você logo em seguida, use sempre 'para eu' ('para eu revisar')."
        ),
        "check_question": {
            "prompt": "O que está certo e o que está errado em: 'Trouxe bastantes questões para mim resolver, pois estou meia cansada'?",
            "answer": "'Bastantes questões' está certo (= muitas), mas há dois erros: deve ser 'para eu resolver' (sujeito do infinitivo) e 'meio cansada' (advérbio invariável = um pouco).",
        },
    },
    "pt03-s2": {
        "easy_explanation": (
            "Resolva quase toda questão de 'QUE' com dois testes de bolso: trocou só o 'que' por 'o qual / a qual'? "
            "Pronome relativo; trocou a oração inteira após o verbo por 'ISSO'? Conjunção integrante. "
            "Para o 'SE' ligado a verbo na 3ª pessoa, cheque a preposição do verbo: sem preposição obrigatória "
            "(VTD/VTDI), aceita voz passiva analítica e concorda no plural → Pronome Apassivador ('Alugam-se salas'); "
            "com preposição obrigatória ou sem objeto (VTI/VI/VL), trava no singular → Índice de Indeterminação ('Precisa-se de salas')."
        ),
        "check_question": {
            "prompt": "Classifique a partícula 'se' em: (1) 'Publicaram-se os gabaritos' e (2) 'Trata-se de normas rigorosas'.",
            "answer": "Em (1) é Pronome Apassivador (VTD; equivale a 'Os gabaritos foram publicados' e concorda no plural); em (2) é Índice de Indeterminação do Sujeito (VTI com 'de'; permanece no singular).",
        },
    },
    "pt03-s3": {
        "easy_explanation": (
            "Verbos derivados copiam fielmente o verbo-mãe: como 'ver' faz 'quando eu VIR', 'ter' faz 'se eu TIVER' "
            "e 'pôr' faz 'se eu PUSER', seus filhos viram obrigatoriamente 'revir/previr', 'mantiver/obtiver' e "
            "'propuser/compuser' (jamais 'se manter' ou 'se propor'). Na correlação verbal, lembre a dupla fixa: "
            "imperfeito do subjuntivo (-sse) pede futuro do pretérito (-ria), e futuro do subjuntivo pede futuro do "
            "presente. Nos duplos particípios, 'ter/haver' combinam com a forma longa ('tinha entregado') e 'ser/estar' com a curta ('foi entregue')."
        ),
        "check_question": {
            "prompt": "Corrija a frase: 'Se o gestor manter o cronograma e propor melhorias, a equipe evitaria atrasos.'",
            "answer": "'Se o gestor mantiver o cronograma e propuser melhorias, a equipe evitará atrasos' (futuro do subjuntivo derivado de ter/pôr correlacionado com futuro do presente; ou 'mantivesse / propusesse / evitaria').",
        },
    },
    "pt03-s4": {
        "easy_explanation": (
            "Para nunca confundir parassíntese com derivação prefixal e sufixal, faça o teste de tampar cada ponta: "
            "esconda o prefixo e leia; depois esconda o sufixo e leia. Se nenhuma das duas metades existir sozinha "
            "('anoitecer' → não existem 'anoite' nem 'noitecer'), é parassíntese; se existir palavra real "
            "('infelizmente' → existem 'infeliz' e 'felizmente'), é prefixal e sufixal. Na composição, radicais "
            "intactos dão justaposição ('passatempo'); radicais que perdem som dão aglutinação ('planalto')."
        ),
        "check_question": {
            "prompt": "Qual é o processo de formação de 'envelhecer' e de 'deslealdade'?",
            "answer": "'Envelhecer' é derivação parassintética (prefixo e sufixo inseparáveis: não existem 'envelho' nem 'velhecer'); 'deslealdade' é derivação prefixal e sufixal (existem 'desleal' e 'lealdade').",
        },
    },
    "pt03-s5": {
        "easy_explanation": (
            "Converta voz ativa para passiva analítica usando a regra do '+1 verbo': conte os verbos da ativa e "
            "garanta exatamente um verbo a mais na passiva, colocando o auxiliar 'SER' no exato tempo e modo do "
            "verbo principal da ativa. Assim, se a ativa tem 2 verbos ('estava analisando'), a passiva precisa de 3 "
            "('estavam sendo analisados'), sem jamais pular o aspecto contínuo. E lembre o bloqueio: sem objeto "
            "direto (como em 'precisar de' ou 'obedecer a'), não existe transposição para a voz passiva."
        ),
        "check_question": {
            "prompt": "Converta para a voz passiva analítica preservando tempo e aspecto: 'A banca estava revisando os recursos.'",
            "answer": "'Os recursos estavam sendo revisados pela banca.' A locução de 2 verbos na ativa vira locução de 3 verbos na passiva ('estavam sendo revisados') no mesmo tempo.",
        },
    },
    # =========================================================================
    # PT-04
    # =========================================================================
    "pt04-s1": {
        "easy_explanation": (
            "Use um filtro de 3 passos para separar Complemento Nominal (CN) de Adjunto Adnominal (AA): "
            "(1) liga-se a adjetivo ou advérbio? Sempre CN; (2) liga-se a substantivo concreto? Sempre AA; "
            "(3) liga-se a substantivo abstrato? Veja quem pratica e quem sofre — o agente é AA ('crítica do autor' = "
            "autor critica) e o paciente/alvo é CN ('crítica ao projeto' = projeto é criticado). Entre aposto e vocativo, "
            "o vocativo é um chamado direto ao ouvinte, enquanto o aposto apenas explica ou identifica um termo."
        ),
        "check_question": {
            "prompt": "Na frase 'A construção da ponte começou ontem', o termo 'da ponte' é Complemento Nominal ou Adjunto Adnominal?",
            "answer": "Complemento Nominal, pois liga-se ao substantivo abstrato 'construção' indicando o alvo/paciente (a ponte sofre a ação de ser construída).",
        },
    },
    "pt04-s2": {
        "easy_explanation": (
            "Para gabaritar o tópico nº 1 da FUNDATEC, memorize o trio de pegadinhas: CONQUANTO = embora (concessão, "
            "pede subjuntivo); CONTANTO QUE = desde que (condição); PORQUANTO = visto que/pois (causa/explicação). "
            "Ao trocar 'mas/porém' (que pede indicativo) por 'embora/conquanto' (que pede subjuntivo), confira se "
            "o verbo acompanhou a mudança! Nos pronomes relativos, grave duas proibições secas: nunca use artigo "
            "após 'cujo' ('cujas normas', jamais 'cujas as normas') e reserve 'onde' só para lugar físico real."
        ),
        "check_question": {
            "prompt": "Em 'Conquanto o edital seja extenso, a revisão garante bons resultados', qual conjunção substitui 'Conquanto' sem alterar sentido nem gramática?",
            "answer": "'Embora' (ou 'Ainda que' / 'Mesmo que'), pois 'conquanto' tem valor concessivo e já está seguida de verbo no subjuntivo ('seja').",
        },
    },
    "pt04-s3": {
        "easy_explanation": (
            "Na crase, faça primeiro o teste do masculino: troque o substantivo feminino por um masculino — se virar "
            "'AO', há crase ('referiu-se à norma' → 'ao edital'). Antes de confirmar, cheque os proibidos clássicos: "
            "nunca antes de verbo ('a partir de'), palavra masculina, palavras repetidas ('dia a dia') ou 'a' singular "
            "antes de plural ('a normas'). Para lugares, aplique o macete 'vou a, volto DA = crase há; volto DE = "
            "crase pra quê?'. Em regência, corte três vícios da fala: 'implicar' não leva 'em', 'preferir' rejeita "
            "'do que' ('prefiro X a Y') e 'assistir' (ver) exige 'a' ('assistir ao curso')."
        ),
        "check_question": {
            "prompt": "Existe crase em: (1) 'O prazo inicia a partir de amanhã' e (2) 'O projeto visa a modernização do portal'?",
            "answer": "Em (1) NÃO (proibida antes de verbo: 'partir'); em (2) SIM ('visa à modernização'), pois 'visar' (= objetivar) pede preposição 'a' e 'modernização' aceita o artigo 'a' (teste: 'visa ao avanço').",
        },
    },
    "pt04-s4": {
        "easy_explanation": (
            "Na concordância verbal, lembre o 'efeito contágio': 'haver' (= existir) e 'fazer' (= tempo) são "
            "impessoais e puxam o verbo auxiliar para o singular ('Deve haver vagas', 'Vai fazer dois anos'), mas "
            "'existir' varia normalmente ('Devem existir vagas'). Na concordância nominal, 'anexo' varia ('seguem "
            "anexas'), porém 'em anexo' é invariável; e 'é proibido' só varia se houver artigo ('é proibida a entrada'). "
            "Na colocação pronominal, palavras atrativas puxam o pronome para antes (próclise), mas uma vírgula "
            "logo após o advérbio quebra a atração e exige ênclise ('Atualmente, adota-se')."
        ),
        "check_question": {
            "prompt": "Qual frase obedece à norma culta: 'Devem haver ajustes; atualmente, se adota novo padrão' ou 'Deve haver ajustes; atualmente, adota-se novo padrão'?",
            "answer": "A segunda ('Deve haver'; 'atualmente, adota-se'): 'haver' impessoal mantém o auxiliar no singular, e a vírgula após o advérbio bloqueia a próclise, exigindo ênclise.",
        },
    },
    "pt04-s5": {
        "easy_explanation": (
            "Abandone o mito de 'vírgula é pausa para respirar': na sintaxe, a linha direta Sujeito → Verbo → "
            "Complemento JAMAIS pode ser cortada por uma única vírgula. Duas vírgulas (ou dois travessões) entre "
            "sujeito e verbo só são permitidas quando isolam um termo intercalado — por isso, tirar apenas uma "
            "delas sempre gera erro grave. Já nas orações adjetivas com 'que', remover as duas vírgulas preserva a "
            "gramática, mas muda o sentido: transforma afirmação sobre todos (explicativa) em recorte de apenas uma parte (restritiva)."
        ),
        "check_question": {
            "prompt": "Retirar as duas vírgulas de 'Os servidores, que concluíram o curso, receberam certificado' provoca erro gramatical ou alteração de sentido?",
            "answer": "Apenas alteração de sentido (a frase continua gramaticalmente correta): com vírgulas, todos concluíram o curso (explicativa); sem vírgulas, somente a parcela que concluiu recebeu o certificado (restritiva).",
        },
    },
}

__all__ = ["GLOSSARIO_PORTUGUES", "SECOES_PORTUGUES"]
