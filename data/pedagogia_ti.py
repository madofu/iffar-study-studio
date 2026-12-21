"""
Camada pedagógica bilíngue e facilitadora para as apostilas de TI (IFFar 2026 — FUNDATEC).

Exporta:
- GLOSSARIO_TI: glossário bilíngue (termo técnico/inglês -> equivalente em PT -> explicação simples)
  para todos os 8 módulos (`ti-01` a `ti-08`).
- SECOES_TI: explicação facilitadora ("em português claro", com analogia prática) e mini-checagem
  de recordação ativa para todas as 38 seções (`ti-01-s1` a `ti-08-s5`).
"""

from __future__ import annotations

GLOSSARIO_TI: dict[str, list[dict[str, str]]] = {
    "ti-01": [
        {
            "term": "Hashable",
            "pt": "Capaz de gerar código hash (chave válida)",
            "meaning": "Objeto cujo valor não muda durante a vida e pode gerar uma 'impressão digital' numérica fixa para ser chave de dicionário ou elemento de conjunto.",
        },
        {
            "term": "Shallow Copy vs. Deep Copy",
            "pt": "Cópia rasa vs. Cópia profunda",
            "meaning": "A cópia rasa duplica apenas a caixa externa mantendo os mesmos objetos internos compartilhados, enquanto a profunda clona tudo recursivamente.",
        },
        {
            "term": "Type Hints",
            "pt": "Dicas de tipo (anotações de tipo)",
            "meaning": "Etiquetas colocadas em variáveis e funções para documentar os tipos esperados e ajudar ferramentas de checagem, sem travar a execução do Python.",
        },
        {
            "term": "Structural Pattern Matching",
            "pt": "Casamento de padrões estrutural (match/case)",
            "meaning": "Recurso do Python 3.10+ que inspeciona o formato interno de listas, dicionários e objetos para escolher qual bloco executar, sem precisar de break.",
        },
        {
            "term": "Lazy Evaluation",
            "pt": "Avaliação preguiçosa (sob demanda)",
            "meaning": "Estratégia usada por geradores (yield) que calcula um item de cada vez apenas quando você pede, economizando memória.",
        },
        {
            "term": "Decorator",
            "pt": "Decorador",
            "meaning": "Função que embrulha outra função para acrescentar um comportamento extra (como medir tempo ou checar permissão) sem alterar o código interno dela.",
        },
        {
            "term": "Context Manager",
            "pt": "Gerenciador de contexto (bloco with)",
            "meaning": "Mecanismo que abre e fecha automaticamente recursos como arquivos e conexões de banco, garantindo limpeza mesmo se ocorrer um erro.",
        },
        {
            "term": "GIL (Global Interpreter Lock)",
            "pt": "Trava Global do Interpretador",
            "meaning": "Cadeado interno do CPython que deixa apenas uma thread rodar bytecode Python por vez, exigindo múltiplos processos (multiprocessing) para cálculos pesados.",
        },
        {
            "term": "Event Loop",
            "pt": "Laço de eventos",
            "meaning": "Maestrina do asyncio que coordena várias tarefas assíncronas em uma única thread, trocando de tarefa sempre que uma delas espera por rede ou disco (await).",
        },
    ],
    "ti-02": [
        {
            "term": "Big-O / Big-Ômega / Big-Theta",
            "pt": "Limites assintóticos (superior, inferior e justo)",
            "meaning": "Notações matemáticas que indicam como o tempo ou a memória de um algoritmo crescem quando a entrada fica muito grande, ignorando constantes.",
        },
        {
            "term": "Over-allocation",
            "pt": "Pré-alocação com folga",
            "meaning": "Truque interno da lista do Python que reserva espaços extras na memória para que adicionar itens no final com append() seja quase sempre instantâneo O(1).",
        },
        {
            "term": "Open Addressing",
            "pt": "Endereçamento aberto (tabela hash)",
            "meaning": "Técnica usada por dict e set para resolver colisões procurando outra vaga livre dentro da própria tabela, mantendo buscas médias em O(1).",
        },
        {
            "term": "LIFO (Stack)",
            "pt": "Último a entrar, primeiro a sair (Pilha)",
            "meaning": "Estrutura em que você sempre coloca e retira itens pelo mesmo topo, exatamente como uma pilha de pratos.",
        },
        {
            "term": "FIFO (Queue)",
            "pt": "Primeiro a entrar, primeiro a sair (Fila)",
            "meaning": "Estrutura que respeita a ordem de chegada — entra no final e sai pelo início —, implementada com eficiência em Python via collections.deque.",
        },
        {
            "term": "Min-Heap",
            "pt": "Árvore de prioridade mínima",
            "meaning": "Estrutura mantida pelo módulo heapq em que o menor elemento fica sempre no topo, permitindo consulta em O(1) e inserção/remoção em O(log n).",
        },
        {
            "term": "BST (Binary Search Tree)",
            "pt": "Árvore Binária de Busca",
            "meaning": "Árvore onde todo valor menor fica à esquerda e todo valor maior fica à direita, acelerando buscas quando está bem balanceada.",
        },
        {
            "term": "In-place",
            "pt": "No próprio lugar (sem criar cópia)",
            "meaning": "Operação como list.sort() que reorganiza a lista original diretamente na memória e retorna None, em vez de devolver uma nova lista.",
        },
        {
            "term": "Estabilidade (Stable Sort)",
            "pt": "Ordenação estável",
            "meaning": "Propriedade de algoritmos como Timsort e Merge Sort que preservam a ordem original entre elementos empatados na chave de ordenação.",
        },
    ],
    "ti-03": [
        {
            "term": "Name Mangling",
            "pt": "Desfiguração de nome (__atributo)",
            "meaning": "Renomeação automática feita pelo Python de __x para _Classe__x para evitar colisão acidental em herança, sem criar privacidade absoluta.",
        },
        {
            "term": "MRO (Method Resolution Order)",
            "pt": "Ordem de Resolução de Métodos",
            "meaning": "Sequência exata, calculada pela Linearização C3, que o Python percorre ao procurar um método em classes com herança simples ou múltipla.",
        },
        {
            "term": "Mixin",
            "pt": "Classe acessória combinável",
            "meaning": "Classe pequena pensada para ser misturada por herança múltipla e acrescentar uma capacidade reutilizável (como logging ou serialização).",
        },
        {
            "term": "Duck Typing",
            "pt": "Tipagem pato (polimorfismo comportamental)",
            "meaning": "Filosofia do Python em que importa se o objeto tem os métodos necessários ('anda e grasna como pato'), e não de qual classe ele herdou.",
        },
        {
            "term": "Dunder Methods",
            "pt": "Métodos especiais de duplo sublinhado",
            "meaning": "Métodos como __init__, __repr__ e __eq__ que ensinam suas classes a funcionar com print(), ==, len(), for e outros recursos nativos do Python.",
        },
        {
            "term": "Dataclass",
            "pt": "Classe de dados (@dataclass)",
            "meaning": "Decorador nativo que gera automaticamente __init__, __repr__ e __eq__ para classes focadas em armazenar dados estruturados.",
        },
        {
            "term": "ABC (Abstract Base Class)",
            "pt": "Classe Base Abstrata",
            "meaning": "Molde contratual que define métodos obrigatórios (@abstractmethod) e impede criar objetos diretamente até que uma subclasse os implemente.",
        },
        {
            "term": "SOLID",
            "pt": "5 princípios de design orientado a objetos",
            "meaning": "Sigla para Responsabilidade Única, Aberto/Fechado, Substituição de Liskov, Segregação de Interfaces e Inversão de Dependência.",
        },
        {
            "term": "Padrões GoF (Gang of Four)",
            "pt": "Catálogo clássico de 23 padrões de projeto",
            "meaning": "Soluções arquiteturais consagradas para problemas recorrentes de código, divididas em Criacionais, Estruturais e Comportamentais.",
        },
    ],
    "ti-04": [
        {
            "term": "Stateless",
            "pt": "Sem estado no servidor",
            "meaning": "Característica do HTTP e do REST em que o servidor não guarda memória da requisição anterior; cada pedido precisa trazer todas as informações e credenciais.",
        },
        {
            "term": "Idempotência (Idempotent)",
            "pt": "Efeito repetível sem alterar o resultado final",
            "meaning": "Propriedade de métodos como GET, PUT e DELETE em que repetir o mesmo pedido 1 ou 10 vezes deixa o servidor exatamente no mesmo estado final.",
        },
        {
            "term": "CORS e Preflight (OPTIONS)",
            "pt": "Compartilhamento entre origens e pré-verificação",
            "meaning": "Mecanismo de segurança do navegador que pergunta ao servidor (via OPTIONS) se um site de outro domínio tem autorização para ler a resposta da API.",
        },
        {
            "term": "MVT (Model-View-Template)",
            "pt": "Modelo-Visão-Template (arquitetura do Django)",
            "meaning": "Variação do MVC no Django onde o Model cuida do banco, a View contém a lógica da requisição (papel do Controller) e o Template gera o HTML.",
        },
        {
            "term": "Endpoint e Payload",
            "pt": "Ponto de extremidade (rota) e carga útil (dados)",
            "meaning": "Endpoint é o endereço URL de um recurso na API (ex.: /alunos), e payload é o pacote de dados JSON trafegado no corpo da requisição ou resposta.",
        },
        {
            "term": "Over-fetching / Under-fetching",
            "pt": "Excesso ou falta de dados na resposta",
            "meaning": "Problemas típicos do REST quando uma rota devolve campos demais que você não usa (over) ou exige várias chamadas extras para montar a tela (under).",
        },
        {
            "term": "Box Model",
            "pt": "Modelo de Caixa do CSS",
            "meaning": "Estrutura retangular de todo elemento HTML formada de dentro para fora por conteúdo, preenchimento interno (padding), borda (border) e margem externa (margin).",
        },
        {
            "term": "Hoisting e Temporal Dead Zone",
            "pt": "Içamento e Zona Morta Temporal (JavaScript)",
            "meaning": "Declarações var sobem ao topo valendo undefined (hoisting), enquanto let e const ficam bloqueadas na Zona Morta Temporal até sua linha de declaração.",
        },
        {
            "term": "Event Delegation / Bubbling",
            "pt": "Delegação e borbulhamento de eventos",
            "meaning": "Técnica de colocar um único ouvinte no elemento pai para capturar cliques dos filhos conforme o evento sobe pela árvore do DOM.",
        },
    ],
    "ti-05": [
        {
            "term": "DDL / DML / DCL / TCL",
            "pt": "Subconjuntos de comandos SQL",
            "meaning": "Divisão didática do SQL: estrutura das tabelas (DDL), dados (DML), permissões (DCL) e controle de transações como COMMIT e ROLLBACK (TCL).",
        },
        {
            "term": "CTE (Common Table Expression)",
            "pt": "Expressão de Tabela Comum (cláusula WITH)",
            "meaning": "Consulta temporária nomeada escrita no topo com WITH para deixar queries complexas organizadas em etapas legíveis.",
        },
        {
            "term": "EXPLAIN / Seq Scan vs. Index Scan",
            "pt": "Plano de execução (varredura total vs. índice)",
            "meaning": "Comando que revela se o banco está lendo a tabela inteira linha por linha (Seq Scan) ou indo direto ao dado pelo índice (Index Scan).",
        },
        {
            "term": "ACID",
            "pt": "Atomicidade, Consistência, Isolamento e Durabilidade",
            "meaning": "Conjunto de quatro garantias que impedem transações concorrentes ou quedas de energia de deixarem o banco relacional em estado corrompido.",
        },
        {
            "term": "Dirty / Non-Repeatable / Phantom Read",
            "pt": "Leitura suja, não repetível e fantasma",
            "meaning": "Três anomalias de concorrência em banco: ler dado não confirmado (suja), ver a mesma linha mudar no meio da transação (não repetível) ou surgirem novas linhas (fantasma).",
        },
        {
            "term": "ORM (Object-Relational Mapper)",
            "pt": "Mapeador Objeto-Relacional",
            "meaning": "Camada como SQLAlchemy ou Django ORM que traduz tabelas e linhas do banco em classes e objetos Python com SQL parametrizado.",
        },
        {
            "term": "Problema N+1 (Lazy Loading)",
            "pt": "Disparo excessivo de consultas sob demanda",
            "meaning": "Gargalo de performance em que 1 consulta busca N registros e um laço dispara mais N consultas extras para buscar dados relacionados de cada item.",
        },
        {
            "term": "Sharding e BASE",
            "pt": "Particionamento horizontal e modelo flexível NoSQL",
            "meaning": "Sharding divide os dados entre vários servidores para escalar; BASE aceita consistência eventual em troca de alta disponibilidade.",
        },
        {
            "term": "Teorema CAP",
            "pt": "Consistência, Disponibilidade e Tolerância a Partição",
            "meaning": "Regra de sistemas distribuídos segundo a qual, quando a rede se parte (P), é obrigatório escolher entre garantir dados idênticos (CP) ou responder sempre (AP).",
        },
    ],
    "ti-06": [
        {
            "term": "Include vs. Extend (UML)",
            "pt": "Inclusão obrigatória vs. Extensão opcional",
            "meaning": "Nos Casos de Uso, <<include>> indica passo obrigatório (seta sai do base) e <<extend>> indica comportamento opcional (seta aponta PARA o base).",
        },
        {
            "term": "Fixture",
            "pt": "Preparador reutilizável de cenário de teste",
            "meaning": "Função do pytest que monta previamente dados, conexões ou objetos de apoio e os injeta automaticamente nos testes que precisam deles.",
        },
        {
            "term": "Mock / Stub / Fake / Spy",
            "pt": "Dublês de teste (simuladores)",
            "meaning": "Objetos substitutos usados nos testes unitários para isolar o código de bancos e APIs externas, devolvendo valores fixos ou verificando chamadas.",
        },
        {
            "term": "TDD (Red-Green-Refactor)",
            "pt": "Desenvolvimento Guiado por Testes",
            "meaning": "Ciclo em três passos: escreve-se primeiro um teste que falha (Red), faz-se o mínimo para passar (Green) e depois limpa-se o código (Refactor).",
        },
        {
            "term": "Staging Area (Index)",
            "pt": "Área de preparação do Git",
            "meaning": "Estação intermediária onde ficam os arquivos marcados com git add antes de serem gravados definitivamente no histórico com git commit.",
        },
        {
            "term": "Merge vs. Rebase",
            "pt": "Fusão preservando histórico vs. Reaplicação linear",
            "meaning": "Merge junta duas branches mantendo o registro da bifurcação; rebase move e reescreve commits sobre outra base deixando a linha do tempo reta.",
        },
        {
            "term": "Reset vs. Revert",
            "pt": "Voltar no tempo reescrevendo vs. Desfazer com novo commit",
            "meaning": "Reset apaga/move ponteiros do histórico (só seguro localmente); revert cria um novo commit inverso preservando o histórico compartilhado.",
        },
        {
            "term": "WIP (Work In Progress)",
            "pt": "Limite de trabalho em andamento (Kanban)",
            "meaning": "Teto máximo de tarefas simultâneas em uma coluna do quadro Kanban para evitar acúmulo, sobrecarga e gargalos escondidos.",
        },
        {
            "term": "Lead Time vs. Cycle Time",
            "pt": "Tempo total do pedido vs. Tempo efetivo de execução",
            "meaning": "Lead Time conta desde o momento em que o cliente pede a tarefa até a entrega; Cycle Time conta apenas desde que o time começa a desenvolvê-la.",
        },
    ],
    "ti-07": [
        {
            "term": "AuthN vs. AuthZ",
            "pt": "Autenticação vs. Autorização",
            "meaning": "Autenticação comprova quem você é (login/senha/MFA); Autorização decide o que você tem permissão para ver ou fazer depois de entrar.",
        },
        {
            "term": "RBAC (Role-Based Access Control)",
            "pt": "Controle de Acesso Baseado em Papéis",
            "meaning": "Modelo em que permissões são dadas a perfis (ex.: 'Servidor', 'Admin') e os usuários recebem esses perfis em vez de permissões soltas.",
        },
        {
            "term": "Salt (Sal Criptográfico)",
            "pt": "Valor aleatório único somado à senha",
            "meaning": "Sequência aleatória exclusiva por usuário misturada à senha antes do hash (Argon2id/bcrypt) para impedir ataques com tabelas pré-calculadas.",
        },
        {
            "term": "JWT (JSON Web Token)",
            "pt": "Token Web em JSON assinado (Header.Payload.Signature)",
            "meaning": "Crachá digital compacto cuja assinatura prova que não foi adulterado, mas cujo conteúdo em Base64URL pode ser lido por qualquer pessoa.",
        },
        {
            "term": "OAuth 2.0 + PKCE e OIDC",
            "pt": "Delegação de autorização segura e camada de identidade",
            "meaning": "OAuth 2.0 autoriza um app a usar recursos sem pedir sua senha (PKCE evita roubo do código), e o OpenID Connect acrescenta a autenticação (ID Token).",
        },
        {
            "term": "IDOR (Broken Access Control)",
            "pt": "Referência Direta Insegura a Objeto",
            "meaning": "Falha crítica em que basta trocar um número na URL (/notas/105 para /notas/106) para ver dados de outra pessoa por falta de checagem no servidor.",
        },
        {
            "term": "XSS vs. CSRF",
            "pt": "Injeção de script no navegador vs. Requisição forjada",
            "meaning": "No XSS o invasor roda JavaScript malicioso na página da vítima; no CSRF ele engana o navegador já logado para enviar uma ação sem o usuário querer.",
        },
        {
            "term": "SSRF (Server-Side Request Forgery)",
            "pt": "Falsificação de requisição feita pelo servidor",
            "meaning": "Ataque em que o invasor convence o próprio servidor a acessar endereços internos ou metadados de nuvem que não deveriam ser expostos.",
        },
        {
            "term": "Privacy by Design e DPO",
            "pt": "Privacidade desde a concepção e Encarregado de Dados",
            "meaning": "Princípio da LGPD de projetar sistemas já protegendo e minimizando dados pessoais, com o Encarregado (DPO) como ponte entre instituição, titulares e ANPD.",
        },
    ],
    "ti-08": [
        {
            "term": "SIGTERM vs. SIGKILL",
            "pt": "Encerramento gracioso (15) vs. Término forçado (9)",
            "meaning": "SIGTERM pede educadamente para o programa salvar tudo e fechar; SIGKILL manda o kernel encerrar o processo na hora, sem chance de defesa.",
        },
        {
            "term": "Shebang e Pipe",
            "pt": "Linha do interpretador (#!) e encadeamento de comandos (|)",
            "meaning": "Shebang diz ao Linux qual shell executa o script, e o pipe conecta a saída de um comando diretamente na entrada do comando seguinte.",
        },
        {
            "term": "WSGI vs. ASGI",
            "pt": "Interface Python síncrona vs. assíncrona",
            "meaning": "WSGI atende uma requisição por vez por trabalhador (Gunicorn + Flask/Django); ASGI suporta async/await e WebSockets (Uvicorn + FastAPI).",
        },
        {
            "term": "Reverse Proxy",
            "pt": "Proxy reverso (ex.: Nginx na borda)",
            "meaning": "Servidor de frente que recebe todos os pedidos da internet em nome do backend, cuidando de HTTPS, arquivos estáticos e divisão de carga.",
        },
        {
            "term": "Namespaces e cgroups",
            "pt": "Isolamento e limite de recursos em contêineres Linux",
            "meaning": "Mecanismos do kernel Linux usados pelo Docker: namespaces isolam o que o contêiner enxerga e cgroups limitam quanta CPU e RAM ele pode gastar.",
        },
        {
            "term": "CMD vs. ENTRYPOINT",
            "pt": "Comando padrão sobrescrevível vs. Executável fixo",
            "meaning": "No Dockerfile, ENTRYPOINT fixa o programa principal do contêiner enquanto CMD define os argumentos padrão que podem ser trocados no docker run.",
        },
        {
            "term": "Bind Mount vs. Volume Nomeado",
            "pt": "Pasta da máquina hospedeira vs. Volume gerenciado pelo Docker",
            "meaning": "Ambos salvam dados fora do contêiner efêmero; bind mounts espelham uma pasta local (ótimo para dev) e volumes nomeados são gerenciados pelo Docker (produção).",
        },
        {
            "term": "Blue-Green e Canary Release",
            "pt": "Implantação Azul-Verde e Liberação Canário",
            "meaning": "Estratégias seguras de deploy: Blue-Green troca o tráfego entre dois ambientes completos com reversão instantânea; Canary testa a versão nova em uma fatia pequena de usuários.",
        },
        {
            "term": "Liveness vs. Readiness Probe",
            "pt": "Sonda de vitalidade vs. Sonda de prontidão",
            "meaning": "Liveness checa se o processo travou e precisa ser reiniciado; Readiness checa se o serviço já está pronto para receber tráfego do balanceador.",
        },
    ],
}


SECOES_TI: dict[str, dict[str, object]] = {
    # =========================================================================
    # MÓDULO TI-01 — PYTHON 3.10+
    # =========================================================================
    "ti-01-s1": {
        "easy_explanation": (
            "Pense nas variáveis em Python como etiquetas de post-it coladas em caixas na memória, e não como as caixas em si. "
            "Tipos imutáveis (como números, textos e tuplas simples) funcionam como caixas lacradas: não mudam por dentro e por isso podem virar chaves de dicionário. "
            "Já listas e dicionários são caixas abertas que mudam de conteúdo; por isso, copiar com `b = a` apenas cola dois post-its na mesma caixa, e você precisa de cópia rasa ou profunda quando quiser independência real."
        ),
        "check_question": {
            "prompt": "Uma tupla como `([1, 2], 'iffar')` pode ser usada como chave de um dicionário em Python?",
            "answer": "Não! Uma tupla só é hashable se TODOS os seus elementos internos também forem imutáveis/hashables; como ela contém uma lista mutável, lança `TypeError`.",
        },
    },
    "ti-01-s2": {
        "easy_explanation": (
            "O controle de fluxo moderno do Python permite escrever regras mais limpas: o `match/case` funciona como uma triagem inteligente que abre pacotes e confere tanto a forma quanto os valores internos de uma vez só. "
            "Nas funções, imagine os escopos LEGB como círculos concêntricos — o Python procura primeiro dentro da função e só depois vai olhando para fora até chegar nos comandos nativos. "
            "Já as dicas de tipo (*Type Hints*) são como placas de trânsito: orientam desenvolvedores e ferramentas como o `mypy`, mas o interpretador não multa nem trava a execução sozinho se alguém passar outro tipo."
        ),
        "check_question": {
            "prompt": "Por que escrever `def registrar(item, historico=[]):` é um erro clássico em Python?",
            "answer": "Porque o valor padrão mutável `[]` é criado uma única vez na definição da função (`def`) e compartilhado entre todas as chamadas futuras; use `None` como padrão e crie a lista dentro da função.",
        },
    },
    "ti-01-s3": {
        "easy_explanation": (
            "Imagine a diferença entre comprar uma caixa fechada com 1 milhão de folhas de papel (uma *list comprehension*, que ocupa espaço inteiro na mesa) e ter uma impressora que imprime uma folha de cada vez conforme você pede (um gerador com `yield`, usando memória constante). "
            "Os decoradores (*decorators*) são como capas protetoras que você veste em uma função para ganhar superpoderes — medir tempo, registrar logs — sem mexer no código dela. "
            "Por fim, o gerenciador de contexto (`with`) é como uma porta com mola automática: mesmo que você tropece e ocorra uma exceção, o arquivo ou conexão fecha sozinho ao sair."
        ),
        "check_question": {
            "prompt": "Se você empilhar `@dec_a` em cima de `@dec_b` sobre `def f():`, qual decorador envolve `f` primeiro na definição?",
            "answer": "`dec_b` envolve `f` primeiro (de baixo para cima: `f = dec_a(dec_b(f))`), mas na hora da chamada a execução entra primeiro por `dec_a` (de fora para dentro).",
        },
    },
    "ti-01-s4": {
        "easy_explanation": (
            "Pense no GIL como um único microfone em uma sala: várias threads até podem estar presentes, mas só uma fala bytecode Python por vez — por isso, para contas pesadas de CPU você precisa de várias salas independentes (`multiprocessing`). "
            "Já o `asyncio` é como um garçom muito ágil em um restaurante: enquanto a cozinha prepara um pedido (`await`), ele não fica parado esperando, mas anota o pedido da próxima mesa, atendendo milhares de conexões de rede sem travar. "
            "Nas exceções, o bloco `finally` é a garantia absoluta de faxina: aconteça erro ou até um `return`, ele sempre será executado."
        ),
        "check_question": {
            "prompt": "Qual é a diferença prática entre `json.load()` e `json.loads()` — e qual erro acontece se você usar `time.sleep()` dentro de uma função `async def`?",
            "answer": "O `s` indica **string** (`loads` lê texto em memória; `load` lê de um arquivo). Já `time.sleep()` trava toda a thread do *Event Loop* impedindo outras corrotinas de rodarem — use `await asyncio.sleep()`.",
        },
    },
    "ti-01-s5": {
        "easy_explanation": (
            "Um ambiente virtual (`venv`) funciona como uma cozinha isolada para cada receita: o projeto A pode usar Django 4 e o projeto B usar Django 5 sem que um estrague os ingredientes do outro. "
            "Quando você roda `python app.py` diretamente, o Python coloca a etiqueta `__name__ == '__main__'` naquele arquivo, avisando que ele é o ponto de partida e não apenas uma biblioteca importada. "
            "E o `pyproject.toml` virou a ficha técnica oficial única do projeto moderno, reunindo dependências, build e configurações de ferramentas em um só lugar."
        ),
        "check_question": {
            "prompt": "É necessário instalar o `venv` com `pip` antes de criar um ambiente virtual no Python 3.10+?",
            "answer": "Não! O módulo `venv` já faz parte da biblioteca padrão do Python desde a versão 3.3 (quem era pacote externo de terceiros era o antigo `virtualenv`).",
        },
    },

    # =========================================================================
    # MÓDULO TI-02 — ESTRUTURAS DE DADOS, ALGORITMOS E BIG-O
    # =========================================================================
    "ti-02-s1": {
        "easy_explanation": (
            "A notação Big-O não mede quantos segundos um programa leva no seu notebook hoje, e sim o ritmo em que o trabalho explode quando a fila cresce de 10 para 1 milhão de itens. "
            "Pense em procurar um nome em uma lista telefônica: folhear página por página é linear `O(n)`, abrir sempre no meio e descartar metades é logarítmico `O(log n)` e comparar todo mundo com todo mundo é quadrático `O(n²)`. "
            "Na hora de simplificar, olhe apenas para o termo que domina no longo prazo, mas nunca misture variáveis de entradas independentes (`n` e `m` viram `O(n * m)`)."
        ),
        "check_question": {
            "prompt": "Um algoritmo com um laço sobre uma lista de tamanho `n` contendo outro laço sobre uma lista diferente de tamanho `m` tem complexidade `O(n²)`?",
            "answer": "Não! Como as duas entradas têm tamanhos independentes, a complexidade correta é `O(n * m)`, nunca `O(n²)`.",
        },
    },
    "ti-02-s2": {
        "easy_explanation": (
            "Por baixo dos panos, a `list` do Python é uma fileira contínua de cadeiras numeradas: sentar ou levantar na última cadeira (`append`/`pop`) é imediato `O(1)`, mas tirar alguém da primeira cadeira (`pop(0)`) obriga toda a fila a andar uma cadeira para o lado — custando `O(n)`. "
            "Já `dict` e `set` funcionam como guarda-volumes numerados por um cálculo instantâneo (tabela hash): você vai direto na gaveta certa em `O(1)` médio. "
            "Quando precisar tirar do começo e colocar no fim sem lentidão, troque `list` por `collections.deque`, que tem acesso rápido nas duas pontas."
        ),
        "check_question": {
            "prompt": "Qual é a complexidade de `lista.pop(0)` vs. `deque.popleft()` em Python, e qual estrutura deve ser usada para implementar uma fila (FIFO)?",
            "answer": "`lista.pop(0)` custa `O(n)` porque precisa deslocar todos os elementos restantes, enquanto `deque.popleft()` custa `O(1)`; por isso, filas eficientes em Python usam `collections.deque`.",
        },
    },
    "ti-02-s3": {
        "easy_explanation": (
            "Pilha (LIFO) é como uma pilha de pratos limpos: o último que você colocou no topo é o primeiro que sai — exatamente como funciona o Ctrl+Z ou as chamadas de função. "
            "Fila (FIFO) é a fila da padaria: quem chegou primeiro é atendido primeiro. "
            "Já uma Árvore Binária de Busca (BST) organiza os dados como um jogo de 'maior ou menor': menores vão para a esquerda e maiores vão para a direita — mas se você inserir tudo já em ordem crescente sem balancear, a árvore entorta e vira uma simples fila lenta `O(n)`."
        ),
        "check_question": {
            "prompt": "Qual percurso em uma Árvore Binária de Busca (BST) visita todos os elementos em ordem crescente, e qual é o pior caso de busca em uma BST não balanceada?",
            "answer": "O percurso **Em-ordem (*In-order*: Esquerda → Raiz → Direita)** produz a sequência crescente. Sem balanceamento (como AVL/Rubro-Negra), a BST pode degenerar em lista e ter busca `O(n)`.",
        },
    },
    "ti-02-s4": {
        "easy_explanation": (
            "A busca binária só faz mágica (`O(log n)`) quando a coleção já está ordenada — tentar usá-la em uma lista bagunçada é como tentar achar uma palavra em um dicionário com as páginas embaralhadas. "
            "Nos algoritmos de ordenação, pense no Timsort (o motor nativo do Python) como um organizador esperto do mundo real: ele aproveita trechos que já vêm meio ordenados (*runs*), ajeita bloquinhos pequenos com Insertion Sort e junta tudo com Merge Sort sem perder a ordem de empates (estável)."
        ),
        "check_question": {
            "prompt": "Qual é o retorno de `lista.sort()` em Python, e qual é a complexidade de pior caso do Quick Sort?",
            "answer": "`lista.sort()` ordena no próprio lugar (*in-place*) e retorna **`None`** (use `sorted()` para ganhar uma nova lista). Já o Quick Sort tem pior caso **`O(n²)`** quando escolhe pivôs ruins.",
        },
    },

    # =========================================================================
    # MÓDULO TI-03 — POO EM PYTHON, SOLID E PADRÕES GOF
    # =========================================================================
    "ti-03-s1": {
        "easy_explanation": (
            "Em uma classe Python, atributos de classe são como um mural no corredor compartilhado por todos os alunos, enquanto atributos de instância (`self.x`) são o caderno individual de cada um. "
            "Sobre os métodos: o normal usa `self` (fala com um objeto específico), `@classmethod` usa `cls` (fala com a fábrica/classe inteira) e `@staticmethod` é uma calculadora solta guardada ali só por organização. "
            "No encapsulamento, o Python confia em 'adultos responsáveis': um sublinhado (`_x`) é um aviso de 'não mexa', e dois (`__x`) renomeiam internamente para evitar esbarrões em herança, mas não trancam a porta com cadeado."
        ),
        "check_question": {
            "prompt": "O duplo sublinhado (`__saldo`) impede totalmente que código externo acesse aquele atributo em Python?",
            "answer": "Não! Ele aplica **desfiguração de nome (*name mangling*)**, renomeando internamente para `_NomeDaClasse__saldo` para evitar colisões em subclasses, mas continua acessível em tempo de execução.",
        },
    },
    "ti-03-s2": {
        "easy_explanation": (
            "Quando uma classe herda de duas mães que têm a mesma avó (o Problema do Diamante), o Python usa a MRO (Linearização C3) como um roteiro de visitas educado: visita primeiro os filhos e só passa pela avó comum depois que todos os ramos abaixo dela já foram visitados. "
            "Por isso o `super()` não pula cegamente para a classe pai escrita entre parênteses, mas passa o bastão para a próxima classe da fila MRO. "
            "E com o *Duck Typing*, o Python não pede 'certidão de herança': se o objeto sabe executar o método esperado, ele entra no jogo."
        ),
        "check_question": {
            "prompt": "No diamante `class D(B, C):` onde `B(A)` e `C(A)`, qual é a ordem exata da MRO de `D`?",
            "answer": "`D -> B -> C -> A -> object`. Pela Linearização C3, a superclasse comum `A` só é visitada após todas as subclasses que herdam dela (`B` e `C`).",
        },
    },
    "ti-03-s3": {
        "easy_explanation": (
            "Os *dunder methods* (com duplo sublinhado) são os 'plugues' que conectam suas classes aos botões nativos do Python: ao definir `__len__` e `__str__`, sua classe passa a responder naturalmente a `len(obj)` e `print(obj)`. "
            "O `@dataclass` elimina código repetitivo gerando construtor e comparação automaticamente — mas exige `field(default_factory=list)` para listas para não compartilhar a mesma lista entre objetos. "
            "Já uma classe abstrata (`ABC`) funciona como um contrato de franquia: só pode abrir loja quem implementar todos os métodos obrigatórios (`@abstractmethod`)."
        ),
        "check_question": {
            "prompt": "Se uma classe herda de `abc.ABC`, mas não tem nenhum método marcado com `@abstractmethod`, é possível instanciá-la?",
            "answer": "Sim! Herdar de `ABC` sozinho não bloqueia a criação de objetos; o `TypeError` só acontece quando existe pelo menos um `@abstractmethod` ainda não implementado.",
        },
    },
    "ti-03-s4": {
        "easy_explanation": (
            "Os 5 princípios SOLID são regras de boa arquitetura para o código não virar um castelo de cartas difícil de mexer. "
            "Pense neles como uma oficina organizada: cada ferramenta tem uma função só (S), você encaixa acessórios novos sem serrar a máquina (O), qualquer peça substituta funciona no encaixe original sem quebrar nada (L), tomadas têm só os pinos que o aparelho usa (I) e você depende do padrão da tomada, não da marca da usina elétrica (D)."
        ),
        "check_question": {
            "prompt": "Qual princípio SOLID é violado quando `ServicoPagamento` instancia diretamente `StripeClient()` dentro do próprio `__init__`?",
            "answer": "O **DIP (Princípio da Inversão de Dependência)**, pois o módulo de alto nível está acoplado a uma implementação concreta em vez de depender de uma abstração (`ABC`/`Protocol`) injetada.",
        },
    },
    "ti-03-s5": {
        "easy_explanation": (
            "Os padrões GoF são receitas testadas há décadas para problemas que todo programador encontra, divididas em três prateleiras: Criacionais (como fabricar objetos), Estruturais (como encaixar peças e fachadas) e Comportamentais (como os objetos conversam e mudam de estratégia). "
            "Use imagens do dia a dia para não confundir na prova: *Adapter* é um adaptador de tomada entre dois padrões incompatíveis, *Facade* é a recepção única de um hotel que resolve tudo nos bastidores, *Proxy* é um segurança na porta controlando acesso e *Strategy* é trocar o trajeto no GPS sem trocar de carro."
        ),
        "check_question": {
            "prompt": "Qual é a diferença principal entre o padrão **Adapter** e o padrão **Facade** (ambos estruturais)?",
            "answer": "O **Adapter** traduz uma interface incompatível para outra que o cliente já espera, enquanto o **Facade** cria uma interface unificada e mais simples na frente de um subsistema complexo.",
        },
    },

    # =========================================================================
    # MÓDULO TI-04 — DESENVOLVIMENTO WEB, APIS PYTHON E FRONT-END
    # =========================================================================
    "ti-04-s1": {
        "easy_explanation": (
            "O HTTP é como um atendimento de balcão sem memória (*stateless*): a cada pedido o cliente precisa mostrar seu crachá (cookie ou token) e dizer o que quer. "
            "Idempotência significa poder apertar o botão do elevador 5 vezes e o resultado ser o mesmo que apertar 1 vez (`PUT`, `DELETE`, `GET`), ao contrário de clicar 5 vezes em 'criar pedido' (`POST`), que gera 5 pedidos. "
            "E lembre-se do CORS: é uma regra de proteção imposta pelo navegador para impedir que uma aba maliciosa leia respostas da sua API sem o servidor autorizar nos cabeçalhos."
        ),
        "check_question": {
            "prompt": "Na prova, qual é a diferença exata entre os códigos HTTP `401 Unauthorized` e `403 Forbidden`?",
            "answer": "`401` indica falha de **autenticação** (o servidor não sabe quem você é ou o token é inválido), enquanto `403` indica falha de **autorização** (você está autenticado, mas não tem permissão para aquele recurso).",
        },
    },
    "ti-04-s2": {
        "easy_explanation": (
            "Escolha de framework Python é como montar uma casa: o Django já vem mobiliado de fábrica (*batteries included*, com ORM e painel Admin), o Flask entrega o terreno vazio para você montar do seu jeito, e o FastAPI é um estúdio moderno assíncrono (ASGI) que valida tudo com Pydantic e gera a documentação Swagger sozinho. "
            "Só cuidado com o apelido das peças no Django (MVT): a `View` do Django é na verdade o cérebro que controla a requisição (o `Controller` do MVC), e quem desenha o HTML é o `Template`."
        ),
        "check_question": {
            "prompt": "No padrão MVT do Django, qual camada equivale conceitualmente ao **Controller** do padrão MVC tradicional?",
            "answer": "A **View** do Django (junto com o roteamento do framework) equivale ao Controller do MVC, enquanto o **Template** equivale à View do MVC.",
        },
    },
    "ti-04-s3": {
        "easy_explanation": (
            "Compare REST e GraphQL como dois jeitos de pedir comida: no REST há vários balcões fixos (`/alunos`, `/cursos`) que entregam pratos prontos — às vezes vem salada que você não pediu (*over-fetching*) ou falta o suco e você pega outra fila (*under-fetching*). "
            "No GraphQL existe um único balcão (`/graphql`) onde você entrega uma lista exata dos ingredientes que quer receber naquela resposta. "
            "Já nos microsserviços, cada equipe cuida de um pequeno serviço independente com seu próprio banco de dados para que uma mudança não derrube o sistema inteiro."
        ),
        "check_question": {
            "prompt": "Por que compartilhar o mesmo banco de dados relacional entre todos os microsserviços é considerado um anti-padrão?",
            "answer": "Porque cria acoplamento forte no esquema das tabelas e quebra a autonomia de implantação independente — cada microsserviço deve possuir seu próprio armazenamento (*Database per Service*).",
        },
    },
    "ti-04-s4": {
        "easy_explanation": (
            "HTML semântico é como organizar um livro com capa (`<header>`), sumário (`<nav>`), capítulos (`<section>`) e rodapé (`<footer>`): tanto pessoas usando leitores de tela quanto buscadores entendem a estrutura instantaneamente. "
            "No CSS, o `box-sizing: border-box` evita a dor de cabeça de somar bordas e preenchimentos por fora da largura declarada. "
            "Para organizar elementos na tela, lembre-se da regra geométrica simples: **Flexbox** alinha em uma direção (uma fila OU uma coluna) e **Grid** monta uma grade inteira (linhas E colunas ao mesmo tempo)."
        ),
        "check_question": {
            "prompt": "No Box Model padrão (`content-box`), qual será a largura total renderizada de uma caixa com `width: 200px`, `padding: 20px` e `border: 2px`?",
            "answer": "**244px** (`200 + 20*2 + 2*2`), porque no `content-box` o `padding` e a `border` são somados por fora; ela só fica com 200px exatos se você definir `box-sizing: border-box`.",
        },
    },
    "ti-04-s5": {
        "easy_explanation": (
            "No JavaScript moderno, abandone o `var` (que vaza de blocos e sobe para o topo) e use `const` por padrão ou `let` quando precisar reatribuir — lembrando que `const` trava a etiqueta, mas ainda deixa editar propriedades dentro de um objeto ou lista. "
            "No navegador, o JS roda em uma fila única (*single-thread*) onde promessas prontas (*Microtasks*) furam a fila na frente de temporizadores como `setTimeout` (*Macrotasks*). "
            "E ao usar `fetch()`, lembre que ele só considera 'erro catastrófico' quando a internet cai: respostas `404` ou `500` chegam normalmente e você precisa checar `response.ok`."
        ),
        "check_question": {
            "prompt": "Se uma chamada `await fetch('/api/x')` receber resposta HTTP `404 Not Found` do servidor, a execução entra automaticamente no bloco `catch`?",
            "answer": "Não! `fetch()` só rejeita a Promise em falhas de rede/conexão/CORS; para tratar status `4xx` ou `5xx`, é obrigatório checar `if (!response.ok)` manualmente.",
        },
    },

    # =========================================================================
    # MÓDULO TI-05 — BANCO DE DADOS, MODELAGEM, SQL, ORM E NOSQL
    # =========================================================================
    "ti-05-s1": {
        "easy_explanation": (
            "Normalizar um banco de dados é como arrumar uma planilha cheia de repetições para evitar corrigir o endereço de um aluno em 20 lugares diferentes. "
            "As três formas normais clássicas seguem uma escada muito intuitiva: **1FN** proíbe vários valores amontoados na mesma célula; **2FN** exige que toda coluna dependa da chave primária inteira (só importa quando a chave é composta!); e **3FN** proíbe colunas não chave dependendo de outras colunas não chave (como guardar cidade dependendo do CEP na tabela de alunos)."
        ),
        "check_question": {
            "prompt": "Uma tabela que já está na 1FN e possui uma chave primária simples (apenas 1 coluna `id`) pode violar a 2FN?",
            "answer": "Não! Ela já está automaticamente na 2FN, porque dependência funcional parcial só pode existir quando a chave primária é **composta** (2 ou mais colunas).",
        },
    },
    "ti-05-s2": {
        "easy_explanation": (
            "O segredo para nunca mais errar SQL em prova é lembrar a ordem em que o banco realmente executa a consulta: ele primeiro pega as tabelas (`FROM`/`JOIN`), filtra linha por linha (`WHERE`), agrupa (`GROUP BY`), filtra os grupos prontos (`HAVING`) e só depois escolhe as colunas (`SELECT`) e ordena (`ORDER BY`). "
            "Por isso o `WHERE` não aceita `AVG()` ou `COUNT()` — os grupos ainda nem existem nessa etapa! "
            "E trate o `NULL` como 'desconhecido': você nunca pergunta se algo é `= NULL`, mas sim se `IS NULL`."
        ),
        "check_question": {
            "prompt": "O que acontece se você fizer `LEFT JOIN` com a tabela `servidores s` e colocar `WHERE s.ativo = TRUE` no final?",
            "answer": "O `WHERE` descarta todas as linhas em que `s.ativo` veio `NULL` (departamentos sem servidores), transformando silenciosamente o `LEFT JOIN` em um `INNER JOIN`; esse filtro deve ir na cláusula `ON`.",
        },
    },
    "ti-05-s3": {
        "easy_explanation": (
            "Um índice B-Tree é como o índice remissivo ordenado no final de um livro: ajuda a achar páginas e intervalos rapidamente, mas exige atualizar o índice sempre que você escreve páginas novas. "
            "Já as transações ACID funcionam como uma transferência bancária segura: ou sai da conta A e entra na B por inteiro (Atomicidade), respeitando regras (Consistência), sem que outro caixa veja a conta pela metade (Isolamento) e ficando gravado mesmo se faltar luz (Durabilidade). "
            "Quanto maior o nível de isolamento, menos anomalias de concorrência ocorrem, ao custo de mais controle."
        ),
        "check_question": {
            "prompt": "Qual é a diferença entre **Non-Repeatable Read** (Leitura Não Repetível) e **Phantom Read** (Leitura Fantasma)?",
            "answer": "Na **Leitura Não Repetível**, a mesma linha lida duas vezes muda de valor por causa de um `UPDATE` confirmado; na **Leitura Fantasma**, uma consulta por faixa (`WHERE`) passa a retornar novas linhas inseridas (ou menos linhas deletadas) por outra transação.",
        },
    },
    "ti-05-s4": {
        "easy_explanation": (
            "O ORM funciona como um tradutor automático entre suas classes Python e as tabelas do banco. "
            "Porém, se você não tomar cuidado, cai no famoso Problema N+1: é como ir ao supermercado 1 vez pegar a lista de 50 receitas e depois voltar ao mercado 50 vezes separadas, uma para comprar o tempero de cada receita! "
            "Para resolver isso, você avisa o ORM para trazer tudo junto de uma só vez: `select_related` faz um `JOIN` para relações de 1 item, e `prefetch_related` traz coleções de vários itens em uma segunda consulta rápida."
        ),
        "check_question": {
            "prompt": "No Django ORM, quando usar `select_related()` e quando usar `prefetch_related()` para evitar o problema N+1?",
            "answer": "Use `select_related()` (SQL `JOIN`) para relacionamentos de valor único (`ForeignKey` e `OneToOneField`), e `prefetch_related()` (segunda consulta `IN` + junção em Python) para coleções (`ManyToManyField` e relações reversas).",
        },
    },
    "ti-05-s5": {
        "easy_explanation": (
            "Bancos NoSQL nasceram para cenários em que uma tabela rígida única não dá conta da escala ou do formato variado dos dados: chave-valor (Redis) é um post-it ultrarrápido na memória, documentos (MongoDB) guardam fichas JSON flexíveis, colunar (Cassandra) engole toneladas de sensores/logs e grafos (Neo4j) mapeiam redes de conexões. "
            "No Teorema CAP, imagine duas filiais de um banco cujo cabo de internet entre elas rompeu (Partição): ou você pausa o atendimento até a linha voltar para ninguém sacar em dobro (CP — Consistência), ou continua atendendo e acerta as contas depois (AP — Disponibilidade)."
        ),
        "check_question": {
            "prompt": "A letra **C** (Consistência) do Teorema CAP significa exatamente a mesma coisa que a letra **C** de ACID?",
            "answer": "Não! Em ACID, Consistência significa respeitar as regras e restrições do banco (PK, FK, CHECK); no CAP, significa que todas as réplicas distribuídas enxergam exatamente o dado mais recente ao mesmo tempo.",
        },
    },

    # =========================================================================
    # MÓDULO TI-06 — ENGENHARIA DE SOFTWARE, UML, TESTES, GIT E ÁGIL
    # =========================================================================
    "ti-06-s1": {
        "easy_explanation": (
            "Separar requisitos fica muito fácil com duas perguntas: se responde **o que** o sistema faz (emitir boletim, cadastrar aluno), é **Requisito Funcional**; se responde **como** ou com qual qualidade ele faz (responder em menos de 200ms, criptografar senhas, funcionar no celular), é **Requisito Não Funcional**. "
            "Já os modelos de processo dizem como o projeto anda: Cascata vai em linha reta sem voltar atrás, Espiral gira focando em controlar riscos a cada volta e o Ágil entrega pedaços prontos em ciclos curtos colhendo retorno do usuário."
        ),
        "check_question": {
            "prompt": "Exigir que o portal acadêmico tenha 99,9% de disponibilidade e use TLS 1.3 é um Requisito Funcional ou Não Funcional?",
            "answer": "É um **Requisito Não Funcional (RNF)**, pois define atributos de qualidade e restrições operacionais (disponibilidade e segurança), e não uma funcionalidade específica do usuário.",
        },
    },
    "ti-06-s2": {
        "easy_explanation": (
            "A UML divide os diagramas como uma planta de prédio versus o vídeo das pessoas circulando nele: diagramas **Estruturais** (Classes, Componentes, Implantação) mostram a fotografia estática do sistema, enquanto **Comportamentais** (Casos de Uso, Sequência, Atividades, Estados) mostram a ação acontecendo no tempo. "
            "No Diagrama de Classes, memorize o losango no lado do TODO: losango vazio (Agregação) é uma turma e seus alunos (se a turma acabar, o aluno continua existindo); losango preto (Composição) é um prédio e seus cômodos (demoliu o prédio, os cômodos somem juntos)."
        ),
        "check_question": {
            "prompt": "Em um Diagrama de Casos de Uso UML, para qual lado aponta a seta tracejada no relacionamento `<<extend>>`?",
            "answer": "A seta do `<<extend>>` aponta do caso de uso **opcional/estensor PARA o caso de uso base** (ao contrário do `<<include>>`, cuja seta sai do base para o incluído obrigatório).",
        },
    },
    "ti-06-s3": {
        "easy_explanation": (
            "Testar software é como inspecionar um carro: teste **caixa-preta** dirige o carro conferindo se acelera e freia sem abrir o capô; teste **caixa-branca** abre o capô para inspecionar cada peça e fio do motor. "
            "No Python, o `pytest` domina porque deixa usar `assert` normal, injeta cenários prontos com *fixtures* e isola dependências externas (como e-mail ou banco) usando dublês (*mocks*). "
            "No TDD, você inverte a ordem habitual: escreve primeiro o teste falhando (Vermelho), escreve o código mínimo para passar (Verde) e só então limpa e melhora o código (Refatorar)."
        ),
        "check_question": {
            "prompt": "Se `servico.py` importou `from api import consultar`, qual caminho deve ser passado ao `@patch(...)` do `unittest.mock`?",
            "answer": "`@patch('servico.consultar')`! A regra de ouro do `patch` é substituir o objeto **no módulo onde ele é usado/importado**, e não onde foi originalmente definido.",
        },
    },
    "ti-06-s4": {
        "easy_explanation": (
            "Imagine o Git como um álbum fotográfico em três mesas: na mesa de trabalho (*Working Directory*) você edita os arquivos, com `git add` você escolhe quais fotos vão para a bandeja de seleção (*Staging Area*) e com `git commit` você cola oficialmente aquela foto no álbum (`.git`). "
            "Quando cometer um erro em uma *branch* compartilhada com a equipe, nunca rasgue páginas do álbum (`reset` ou `rebase`): use `git revert`, que cola uma nova página corrigindo o erro de forma segura e transparente para todos."
        ),
        "check_question": {
            "prompt": "Por que devemos usar `git revert` em vez de `git reset` para desfazer um commit que já foi enviado (`push`) para a branch `main`?",
            "answer": "Porque `git reset` reescreve o histórico apagando commits já compartilhados pela equipe, enquanto `git revert` cria um novo commit inverso que desfaz as mudanças sem alterar o histórico público.",
        },
    },
    "ti-06-s5": {
        "easy_explanation": (
            "O Scrum 2020 organiza o trabalho em ciclos curtos (Sprints de até 1 mês) com uma fórmula fácil de lembrar — **3–3–5**: 3 responsabilidades (PO prioriza o valor, SM remove travas e cuida do método, Developers constroem), 3 artefatos cada um com seu compromisso e 5 eventos com relógio marcado. "
            "Já o Kanban é um fluxo contínuo sem Sprints obrigatórias, focado em colocar limite de tarefas abertas ao mesmo tempo (WIP) para que o time termine o que começou antes de puxar mais trabalho."
        ),
        "check_question": {
            "prompt": "No Scrum, qual evento inspeciona o **produto/incremento** construído e qual inspeciona o **processo e o trabalho do time**?",
            "answer": "A **Sprint Review** (Revisão) inspeciona o **Incremento/produto** junto às partes interessadas, enquanto a **Sprint Retrospective** (Retrospectiva) inspeciona **pessoas, processos e ferramentas** para melhoria contínua.",
        },
    },

    # =========================================================================
    # MÓDULO TI-07 — SEGURANÇA DE APLICAÇÕES, OWASP TOP 10 E LGPD
    # =========================================================================
    "ti-07-s1": {
        "easy_explanation": (
            "Pense em entrar em um prédio público: mostrar seu RG na portaria é **Autenticação** (quem é você?), e o crachá dizendo em quais andares você pode entrar é **Autorização** (o que você pode fazer?). "
            "O JWT funciona como uma pulseira de evento assinada com tinta especial: qualquer pessoa consegue ler o que está escrito nela (Base64URL), mas ninguém consegue falsificar ou alterar sem quebrar a assinatura. "
            "Já o OAuth 2.0 é como a chave de manobrista do carro: você autoriza um aplicativo a acessar um recurso limitado sem entregar a senha principal da sua conta."
        ),
        "check_question": {
            "prompt": "Um JWT padrão (JWS) protege o seu `payload` com criptografia sigilosa contra leitura por terceiros?",
            "answer": "Não! O JWT padrão (JWS) é apenas codificado em Base64URL e **assinado** — garante integridade e autenticidade, mas qualquer pessoa pode decodificar o payload; nunca guarde senhas ou segredos nele.",
        },
    },
    "ti-07-s2": {
        "easy_explanation": (
            "A primeira metade do OWASP Top 10 cobre as portas mais abertas por descuido no dia a dia: esquecer de checar no servidor se o usuário é dono do dado (A01/IDOR), deixar senhas fracas ou chaves no Git (A02), colar texto do usuário direto em comandos SQL ou terminal (A03/Injeção), criar fluxos sem limite de tentativas (A04) e subir o sistema para produção com `DEBUG = True` expondo tudo (A05). "
            "A vacina contra SQL Injection é sempre separar código de dados usando consultas parametrizadas."
        ),
        "check_question": {
            "prompt": "Usar um ORM como Django ORM ou SQLAlchemy torna a aplicação 100% imune a SQL Injection em qualquer situação?",
            "answer": "Não! Se o desenvolvedor usar métodos de SQL bruto concatenando strings — como `Model.objects.raw(f'... {x}')` ou `text(f'...')` sem parâmetros — a vulnerabilidade de SQL Injection volta imediatamente.",
        },
    },
    "ti-07-s3": {
        "easy_explanation": (
            "Na segunda metade do OWASP Top 10, o perigo vem de dependências velhas (A06), sessões mal protegidas (A07), desserialização perigosa como `pickle.loads()` que executa código escondido (A08), falta de registros para perceber invasões (A09) e enganar o servidor para acessar a rede interna (A10/SSRF). "
            "Para nunca misturar XSS e CSRF, lembre onde o golpe acontece: no **XSS** o invasor injeta JavaScript dentro da página; no **CSRF** ele se aproveita do cookie de sessão já salvo no navegador para disparar um pedido sem você perceber."
        ),
        "check_question": {
            "prompt": "Por que nunca se deve usar `pickle.loads()` em dados vindos da internet, e qual atributo de cookie impede que um script XSS leia o cookie de sessão?",
            "answer": "`pickle.loads()` pode executar código arbitrário remoto (RCE — falha A08) durante a desserialização; prefira JSON. Já o atributo **`HttpOnly`** bloqueia o acesso do JavaScript (`document.cookie`) ao cookie.",
        },
    },
    "ti-07-s4": {
        "easy_explanation": (
            "A LGPD exige que quem desenvolve sistemas trate dados pessoais como itens sob guarda responsável: colete só o estritamente necessário (minimização), proteja desde o desenho do sistema (*Privacy by Design*) e permita ao cidadão consultar, corrigir ou excluir seus dados. "
            "Nos papéis legais, lembre de uma obra: o **Controlador** (ex.: IFFar) é o dono que toma as decisões, o **Operador** é a empresa contratada que executa o serviço sob ordens e o **Encarregado (DPO)** é o canal oficial de diálogo com os titulares e a ANPD."
        ),
        "check_question": {
            "prompt": "Na LGPD, o consentimento do titular é sempre obrigatório para um órgão público tratar dados pessoais? E dados pseudonimizados saem do escopo da lei?",
            "answer": "Não para ambas! O consentimento é apenas uma das 10 bases legais (órgãos públicos usam muito obrigação legal e políticas públicas), e dados **pseudonimizados** continuam sendo dados pessoais sujeitos à LGPD (apenas dados irreversivelmente **anonimizados** saem do escopo).",
        },
    },

    # =========================================================================
    # MÓDULO TI-08 — IMPLANTAÇÃO, LINUX, SHELL, WSGI/ASGI, NGINX, DOCKER E DEVOPS
    # =========================================================================
    "ti-08-s1": {
        "easy_explanation": (
            "No Linux, o sistema octal de permissões é uma soma rápida de três pesos: ler vale `4`, escrever vale `2` e executar vale `1` — então `755` significa tudo para o dono (`4+2+1`) e ler+entrar para grupo e outros (`4+1`). "
            "Na hora de encerrar um programa travado, pense no `SIGTERM (15)` como bater na porta pedindo para fechar a loja com calma, enquanto `SIGKILL (9)` é puxar o disjuntor na hora. "
            "Para serviços que precisam viver em produção, o `systemd` (`systemctl` e `journalctl`) é o síndico que liga, reinicia e guarda os logs."
        ),
        "check_question": {
            "prompt": "Em um diretório no Linux, qual permissão (`r`, `w` ou `x`) é obrigatória para o usuário conseguir entrar nele com o comando `cd`?",
            "answer": "A permissão de execução (**`x`**, valor `1`)! Ter apenas leitura (`r`) permite listar os nomes de arquivos, mas não permite atravessar nem entrar no diretório com `cd`.",
        },
    },
    "ti-08-s2": {
        "easy_explanation": (
            "Um script Bash automatiza tarefas repetitivas no servidor como uma receita de linha de montagem: o *pipe* (`|`) passa o resultado de uma estação direto para a seguinte, e o modo estrito `set -euo pipefail` faz a esteira parar na hora se qualquer passo falhar em vez de continuar quebrando tudo. "
            "Atenção a duas manias do Bash que derrubam muita gente: nunca coloque espaços em volta do `=` ao criar variáveis, e lembre que o código de saída `$?` igual a **`0`** significa sucesso (e qualquer número diferente de zero indica erro)."
        ),
        "check_question": {
            "prompt": "Qual é a diferença entre executar `cmd > log.txt 2>&1` e inverter para `cmd 2>&1 > log.txt` no Bash?",
            "answer": "O Bash lê da esquerda para a direita: em `> log.txt 2>&1`, primeiro `stdout` vai para o arquivo e depois `stderr` copia esse destino (ambos vão ao arquivo); invertendo (`2>&1 > log.txt`), `stderr` vai para o terminal e só `stdout` vai para o arquivo.",
        },
    },
    "ti-08-s3": {
        "easy_explanation": (
            "Colocar `manage.py runserver` na internet é como usar um carro de teste sem freio ABS em uma rodovia: em produção, o **Nginx** fica na porta da frente como recepcionista rápido (proxy reverso) cuidando do cadeado HTTPS, entregando imagens/CSS e dividindo os visitantes entre vários servidores Python internos. "
            "Por trás dele, **WSGI** (Gunicorn) atende um pedido por vez em cada trabalhador (ótimo para Flask/Django clássico), enquanto **ASGI** (Uvicorn) é assíncrono e obrigatório para aproveitar `async/await` no FastAPI ou WebSockets."
        ),
        "check_question": {
            "prompt": "Qual é a diferença fundamental entre um **Proxy Direto (*Forward Proxy*)** e um **Proxy Reverso (*Reverse Proxy*)** como o Nginx?",
            "answer": "O proxy direto atua em nome dos **clientes** (ex.: filtrando o acesso de uma rede interna à internet), enquanto o **proxy reverso** atua em nome dos **servidores**, recebendo pedidos externos, aplicando TLS e balanceando carga para o backend.",
        },
    },
    "ti-08-s4": {
        "easy_explanation": (
            "Enquanto uma Máquina Virtual carrega uma casa inteira com alicerce próprio (sistema operacional completo e pesado), um contêiner Docker é como um apartamento isolado que compartilha a estrutura do prédio (o kernel do Linux do hospedeiro), subindo em milissegundos. "
            "No `Dockerfile`, lembre da linha do tempo: `RUN` acontece na fábrica quando você monta a imagem, já `CMD` e `ENTRYPOINT` rodam na hora em que o contêiner liga. "
            "Como tudo dentro do contêiner some quando ele é apagado, bancos de dados sempre guardam arquivos em **Volumes**, e o **Docker Compose** sobe vários contêineres juntos conversando pelo nome."
        ),
        "check_question": {
            "prompt": "Colocar `EXPOSE 8000` no `Dockerfile` já publica a porta 8000 na máquina hospedeira automaticamente?",
            "answer": "Não! `EXPOSE` serve apenas como documentação na imagem; para realmente expor a porta no host é obrigatório publicar com `-p 8000:8000` no `docker run` ou na seção `ports:` do Docker Compose.",
        },
    },
    "ti-08-s5": {
        "easy_explanation": (
            "CI/CD funciona como uma linha de inspeção automática de fábrica: toda vez que alguém envia código, a esteira roda testes e checagens (CI); na Entrega Contínua o produto fica embalado pronto aguardando um humano apertar o botão final, enquanto na Implantação Contínua ele vai direto para a vitrine sem clique manual. "
            "Para publicar sem sustos, **Blue-Green** deixa a loja antiga pronta para voltar em 1 segundo caso algo dê errado, e os 3 pilares da Observabilidade são o painel de instrumentos do piloto: **Logs** (diário de eventos), **Métricas** (velocímetro/gráficos) e **Traces** (GPS do caminho inteiro de cada requisição)."
        ),
        "check_question": {
            "prompt": "Qual é a diferença entre **Entrega Contínua (*Continuous Delivery*)** e **Implantação Contínua (*Continuous Deployment*)**, e entre **Liveness** e **Readiness Probe**?",
            "answer": "Na **Entrega Contínua**, a ida para produção exige aprovação manual; na **Implantação Contínua**, o deploy em produção é 100% automático. Já **Liveness** reinicia o contêiner travado, enquanto **Readiness** apenas o retira temporariamente do balanceador até ficar pronto.",
        },
    },
}

__all__ = ["GLOSSARIO_TI", "SECOES_TI"]
