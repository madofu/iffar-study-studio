"""
Banco completo com 75 questões inéditas de Conhecimentos Específicos (TI / Desenvolvedor Python).
Concurso IFFar Edital nº 406/2026 — Banca FUNDATEC (4 alternativas A-D por questão).
"""

from __future__ import annotations

QUESTOES_TI = [
    # =========================================================================
    # MÓDULO TI-01 — PYTHON 3.10+ (q-ti-001 a q-ti-010)
    # =========================================================================
    {
        "id": "q-ti-001",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Funções e parâmetros padrão mutáveis",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Analise o trecho de código em Python 3.12 a seguir:

```python
def adicionar_tag(tag: str, tags: list[str] = []) -> list[str]:
    tags.append(tag)
    return tags

r1 = adicionar_tag("python")
r2 = adicionar_tag("sql", ["db"])
r3 = adicionar_tag("fastapi")
print(r1, r2, r3)
```

Qual será a saída exibida no console?""",
        "options": {
            "A": "['python'] ['db', 'sql'] ['fastapi']",
            "B": "['python', 'fastapi'] ['db', 'sql'] ['python', 'fastapi']",
            "C": "['python'] ['db', 'sql'] ['python', 'fastapi']",
            "D": "TypeError: mutable default argument is not allowed",
        },
        "answer": "B",
        "explanation": (
            "Em Python, valores padrão de parâmetros são avaliados UMA única vez no momento da definição "
            "da função (`def`), e não a cada chamada. Assim, `r1` e `r3` referenciam exatamente a mesma "
            "lista padrão na memória: após `r3 = adicionar_tag('fastapi')`, a lista contém "
            "`['python', 'fastapi']`, refletindo em ambos `r1` e `r3`. Já `r2` recebeu explicitamente "
            "uma lista própria `['db']`, ficando `['db', 'sql']`. A alternativa A ignora o compartilhamento "
            "do default mutável; C esquece que `r1` e `r3` apontam para o mesmo objeto; D está errada "
            "porque Python permite (embora seja anti-padrão) default mutável sem lançar `TypeError`."
        ),
    },
    {
        "id": "q-ti-002",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Mutabilidade, cópia rasa vs profunda e identidade",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Considere o código Python abaixo:

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a)
c = copy.deepcopy(a)

a[0].append(9)
a.append([5, 6])

print(len(b), b[0], len(c), c[0])
```

Assinale a alternativa que apresenta corretamente a saída impressa.""",
        "options": {
            "A": "2 [1, 2, 9] 2 [1, 2]",
            "B": "3 [1, 2, 9] 2 [1, 2]",
            "C": "2 [1, 2] 2 [1, 2]",
            "D": "3 [1, 2, 9] 3 [1, 2, 9]",
        },
        "answer": "A",
        "explanation": (
            "`b = copy.copy(a)` cria uma cópia rasa (*shallow copy*): `b` é uma nova lista externa (por isso "
            "`a.append([5, 6])` NÃO altera `len(b)`, que permanece `2`), mas seus elementos internos continuam "
            "referenciando as mesmas sublistas de `a` (por isso `a[0].append(9)` reflete em `b[0]`, que vira "
            "`[1, 2, 9]`). Já `c = copy.deepcopy(a)` clona recursivamente todos os níveis, mantendo `len(c) == 2` "
            "e `c[0] == [1, 2]`. As demais alternativas confundem o comportamento da lista externa ou das sublistas."
        ),
    },
    {
        "id": "q-ti-003",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Structural Pattern Matching (match/case)",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""A partir do Python 3.10, foi introduzido o recurso de *Structural Pattern Matching* (`match`/`case`). Observe a função abaixo:

```python
def classificar(evento: dict) -> str:
    match evento:
        case {"acao": "saque", "valor": v} if v > 1000:
            return f"revisao:{v}"
        case {"acao": "saque" | "pix", "valor": v}:
            return f"ok:{v}"
        case _:
            return "invalido"

print(classificar({"acao": "saque", "valor": 500, "canal": "app"}))
```

Qual será a saída produzida pela chamada `print(...)`?""",
        "options": {
            "A": "invalido",
            "B": "revisao:500",
            "C": "ok:500",
            "D": "KeyError: 'canal'",
        },
        "answer": "C",
        "explanation": (
            "No `match`/`case` de Python 3.10+, padrões de mapeamento (`dict`) aceitam **chaves extras** no "
            "dicionário avaliado (a chave `'canal'` é ignorada sem erro). No primeiro `case`, a chave `'acao'` "
            "e `'valor'` casam, mas a guarda `if v > 1000` é falsa (`500 > 1000` é `False`), então a avaliação "
            "segue para o segundo `case`, que aceita `'saque' | 'pix'` e retorna `'ok:500'`. Logo, A, B e D "
            "estão incorretas."
        ),
    },
    {
        "id": "q-ti-004",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Decorators empilhados e functools.wraps",
        "difficulty": "Difícil",
        "style_tag": "Código Python",
        "stem": r"""Analise o comportamento dos decorators empilhados no código Python a seguir:

```python
from functools import wraps

def colchetes(func):
    @wraps(func)
    def wrapper():
        return f"[{func()}]"
    return wrapper

def maiusculas(func):
    @wraps(func)
    def wrapper():
        return func().upper()
    return wrapper

@colchetes
@maiusculas
def saudacao():
    return "iffar"

print(saudacao(), saudacao.__name__)
```

O que será exibido no console?""",
        "options": {
            "A": "[IFFAR] wrapper",
            "B": "[IFFAR] saudacao",
            "C": "[iffar] saudacao",
            "D": "[IFFAR] maiusculas",
        },
        "answer": "B",
        "explanation": (
            "Decorators empilhados equivalem a `saudacao = colchetes(maiusculas(saudacao))`. Ao chamar "
            "`saudacao()`, executa-se primeiro o wrapper de `colchetes`, que chama o wrapper de `maiusculas`, "
            "que chama a função original retornando `'iffar'`, convertido para `'IFFAR'` e depois envolvido por "
            "colchetes: `'[IFFAR]'`. Além disso, como ambos os decorators utilizam `@wraps(func)`, os metadados "
            "originais são preservados, mantendo `saudacao.__name__ == 'saudacao'`. Sem `@wraps`, A seria "
            "verdadeira; C e D invertem a transformação ou o metadado."
        ),
    },
    {
        "id": "q-ti-005",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Geradores (yield) e avaliação preguiçosa",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Observe o trecho de código abaixo utilizando uma função geradora:

```python
def pares(limite: int):
    for n in range(limite):
        if n % 2 == 0:
            yield n

g = pares(6)
primeiro = next(g)
restante = list(g)
soma_novamente = sum(g)
print(primeiro, restante, soma_novamente)
```

Qual alternativa indica exatamente a saída gerada?""",
        "options": {
            "A": "0 [2, 4] 0",
            "B": "0 [2, 4] 6",
            "C": "0 [0, 2, 4] 6",
            "D": "StopIteration",
        },
        "answer": "A",
        "explanation": (
            "`pares(6)` produz sob demanda os valores `0, 2, 4`. `next(g)` consome o primeiro valor (`0`). "
            "`list(g)` consome o restante (`[2, 4]`), esgotando o gerador. Como geradores em Python são iteradores "
            "de **passagem única**, `sum(g)` itera sobre um gerador já esgotado (sem lançar `StopIteration` para "
            "o chamador, pois `sum` trata o fim da iteração) e retorna `0`. Por isso B, C e D estão erradas."
        ),
    },
    {
        "id": "q-ti-006",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Tratamento de exceções (try/except/else/finally)",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Qual será a saída do seguinte programa em Python?

```python
def dividir(a: int, b: int) -> str:
    log = []
    try:
        res = a // b
    except ZeroDivisionError:
        log.append("E")
    else:
        log.append(f"OK:{res}")
    finally:
        log.append("F")
    return "-".join(log)

print(dividir(10, 2), "|", dividir(10, 0))
```""",
        "options": {
            "A": "OK:5 | E-F",
            "B": "OK:5-F | E",
            "C": "OK:5-F | E-F",
            "D": "OK:5-F | E-OK:0-F",
        },
        "answer": "C",
        "explanation": (
            "No bloco de exceções do Python: `else` é executado **somente quando nenhuma exceção** ocorre no "
            "`try`; `finally` é executado **sempre**, havendo ou não exceção. Em `dividir(10, 2)`, o `try` tem "
            "sucesso (`res = 5`), entra no `else` (`'OK:5'`) e no `finally` (`'F'`) -> `'OK:5-F'`. Em `dividir(10, 0)`, "
            "lança `ZeroDivisionError`, entra no `except` (`'E'`), pula o `else` e executa o `finally` (`'F'`) -> `'E-F'`."
        ),
    },
    {
        "id": "q-ti-007",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Controle de fluxo (for...else)",
        "difficulty": "Fácil",
        "style_tag": "Código Python",
        "stem": r"""Considere o seguinte trecho de código Python:

```python
def buscar(nums: list[int], alvo: int) -> str:
    for n in nums:
        if n == alvo:
            return "achou"
    else:
        return "ausente"

print(buscar([1, 3, 5], 3), buscar([1, 3, 5], 4))
```

A saída impressa será:""",
        "options": {
            "A": "achou ausente",
            "B": "ausente ausente",
            "C": "achou achou",
            "D": "SyntaxError: invalid syntax",
        },
        "answer": "A",
        "explanation": (
            "A cláusula `else` associada a `for` ou `while` é sintaticamente válida em Python (descartando D) e "
            "só é executada quando o laço termina naturalmente, sem ser interrompido por `break` ou `return`. "
            "Na primeira chamada, `n == 3` dispara `return 'achou'` imediatamente; na segunda, o laço percorre "
            "todos os elementos sem encontrar `4` e entra no `else`, retornando `'ausente'`."
        ),
    },
    {
        "id": "q-ti-008",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Tipos nativos, hashabilidade e PEP 8",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Sobre tipos nativos, sistema de tipagem e diretrizes da PEP 8 em Python 3, analise as assertivas a seguir:

I. Python possui tipagem dinâmica e forte: variáveis não exigem declaração estática de tipo, porém operações entre tipos incompatíveis como `"10" + 5` lançam `TypeError` em vez de realizar coerção implícita.
II. Qualquer objeto do tipo `tuple` pode ser utilizado como chave de um `dict`, independentemente dos tipos de seus elementos internos, por ser um contêiner imutável.
III. De acordo com a PEP 8, comparações com o singleton `None` devem utilizar os operadores `is` ou `is not`, e não `==` ou `!=`.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "Assertiva I correta: Python tem tipagem dinâmica (o tipo pertence ao objeto em runtime) e forte "
            "(não soma `str` com `int` implicitamente). Assertiva II **incorreta**: uma tupla só é *hashable* "
            "(válida como chave de `dict`) se **todos os seus elementos também forem hashables**; por exemplo, "
            "`{([1, 2], 3): 'x'}` lança `TypeError: unhashable type: 'list'`. Assertiva III correta: a PEP 8 "
            "recomenda explicitamente `if x is None:` / `if x is not None:`."
        ),
    },
    {
        "id": "q-ti-009",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "Programação assíncrona (asyncio), GIL e concorrência",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Um Analista de TI do IFFar está desenvolvendo dois serviços em Python (CPython 3.12):
- **Serviço X**: consulta simultaneamente 200 endpoints HTTP externos de APIs governamentais com alta latência de rede (I/O-bound).
- **Serviço Y**: executa cálculos matriciais intensivos em Python puro para processamento de imagens (CPU-bound).

Considerando o comportamento do GIL (*Global Interpreter Lock*) e o ecossistema padrão do Python, assinale a alternativa mais adequada.""",
        "options": {
            "A": "Para o Serviço X, deve-se usar `asyncio` com biblioteca HTTP assíncrona e `await`; para o Serviço Y, `multiprocessing` (múltiplos processos) contorna a limitação do GIL em CPU-bound.",
            "B": "Para ambos os serviços, `asyncio` garante paralelismo real em múltiplos núcleos de CPU, pois o Event Loop elimina o GIL automaticamente.",
            "C": "Para o Serviço Y, `threading` em Python puro é superior a `multiprocessing`, pois threads compartilham memória e executam bytecode Python simultaneamente em todos os núcleos.",
            "D": "No Serviço X, usar `time.sleep()` dentro de funções `async def` libera o Event Loop para outras corrotinas continuarem executando.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Em tarefas I/O-bound com muitas conexões simultâneas (Serviço X), `asyncio` oferece "
            "concorrência cooperativa single-thread extremamente eficiente. Em tarefas CPU-bound em Python puro "
            "(Serviço Y), o GIL impede que múltiplas threads executem bytecode Python simultaneamente no mesmo "
            "processo — logo `multiprocessing` (cada processo com seu próprio interpretador e GIL) proporciona "
            "paralelismo real em múltiplos núcleos. B está errada (`asyncio` é single-thread e não remove o GIL); "
            "C erra sobre o GIL em threads CPU-bound; D erra porque `time.sleep()` bloqueia todo o Event Loop "
            "(o correto é `await asyncio.sleep()`)."
        ),
    },
    {
        "id": "q-ti-010",
        "discipline": "ti",
        "module_id": "ti-01",
        "topic": "JSON, ambientes virtuais (venv) e pyproject.toml",
        "difficulty": "Fácil",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Em relação à manipulação de JSON, ambientes virtuais e empacotamento moderno em Python 3, assinale a alternativa CORRETA.""",
        "options": {
            "A": "A função `json.load()` recebe obrigatoriamente uma `str` em formato JSON e retorna um dicionário Python, enquanto `json.loads()` lê diretamente de um arquivo aberto.",
            "B": "O módulo `venv` exige instalação prévia via `pip install venv`, pois não integra a biblioteca padrão do Python.",
            "C": "O arquivo `pyproject.toml` (PEPs 517, 518 e 621) padroniza a declaração do sistema de build, metadados do projeto, dependências e configurações de ferramentas de desenvolvimento.",
            "D": "O bloco `if __name__ == '__main__':` é executado exclusivamente quando o arquivo `.py` é importado como módulo por outro script.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. `pyproject.toml` é o padrão moderno oficial da comunidade Python para metadados, build "
            "backend e configurações de ferramentas (`pytest`, `ruff`, `mypy`). A inverte as funções: o sufixo "
            "`s` em `loads`/`dumps` indica **string** (`load`/`dump` operam em arquivos). B está incorreta porque "
            "`venv` pertence à biblioteca padrão desde o Python 3.3. D inverte a regra: `__name__ == '__main__'` "
            "só é verdadeiro quando o arquivo é executado diretamente, não quando importado."
        ),
    },

    # =========================================================================
    # MÓDULO TI-02 — ESTRUTURAS DE DADOS, ALGORITMOS E BIG-O (q-ti-011 a q-ti-019)
    # =========================================================================
    {
        "id": "q-ti-011",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Análise assintótica e notação Big-O",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Analise a função abaixo, onde `n` é um inteiro positivo:

```python
def processar(n: int) -> int:
    total = 0
    for i in range(n):
        j = n
        while j > 1:
            total += i + j
            j //= 2
    return total
```

Qual é a complexidade assintótica de tempo da função `processar(n)`?""",
        "options": {
            "A": "O(n)",
            "B": "O(log n)",
            "C": "O(n log n)",
            "D": "O(n²)",
        },
        "answer": "C",
        "explanation": (
            "O laço externo `for i in range(n)` executa exatamente `n` vezes. Para cada iteração do laço externo, "
            "o laço interno `while j > 1` divide `j` por 2 a cada passo (`j //= 2`), executando aproximadamente "
            "`log₂(n)` vezes. Multiplicando os dois laços aninhados, obtém-se complexidade de tempo **`O(n log n)`**. "
            "Logo, A, B e D estão incorretas."
        ),
    },
    {
        "id": "q-ti-012",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Complexidade de list vs collections.deque (Fila FIFO)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Uma rotina de processamento de documentos em Python implementa uma **fila (FIFO)** usando uma `list` nativa, inserindo itens com `fila.append(doc)` e removendo o primeiro item com `fila.pop(0)`. Quando o volume cresceu para 500.000 documentos, o sistema apresentou degradação severa de desempenho.

Qual é a causa técnica desse gargalo e a correção idiomática mais adequada?""",
        "options": {
            "A": "`list.append()` possui complexidade `O(n)`; deve-se substituir `list` por `tuple` imutável.",
            "B": "`list.pop(0)` possui complexidade `O(n)` por exigir o deslocamento de todos os elementos restantes no array dinâmico; deve-se usar `collections.deque` com `append()` e `popleft()` em `O(1)`.",
            "C": "`list.pop(0)` é `O(log n)`, porém sofre contenção de hash; deve-se usar `set.pop()` para garantir ordem FIFO em `O(1)`.",
            "D": "`list` em Python é implementada como lista simplesmente encadeada; deve-se usar `list.insert(0, doc)` para reduzir o custo para `O(1)`.",
        },
        "answer": "B",
        "explanation": (
            "No CPython, `list` é um array dinâmico contíguo de referências: `append()` e `pop()` no final são "
            "`O(1)` amortizado, mas `pop(0)` e `insert(0, x)` deslocam todos os `n - 1` elementos restantes, "
            "custando **`O(n)`** por remoção (tornando o esvaziamento da fila `O(n²)`). A solução padrão da "
            "biblioteca é `collections.deque`, cujas operações `append()` e `popleft()` são **`O(1)`**. "
            "A erra sobre `append` e `tuple`; C erra pois `set` não mantém ordem FIFO; D erra sobre a "
            "implementação interna de `list`."
        ),
    },
    {
        "id": "q-ti-013",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Operações com set e complexidade de busca",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Observe o código Python a seguir:

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
res = sorted((a ^ b) | (a & {2, 3}))
print(res)
```

Qual será a saída exibida no console?""",
        "options": {
            "A": "[1, 2, 3, 5, 6]",
            "B": "[1, 2, 5, 6]",
            "C": "[3, 4]",
            "D": "[1, 2, 3, 4, 5, 6]",
        },
        "answer": "A",
        "explanation": (
            "O operador `^` calcula a **diferença simétrica** (elementos em `a` ou `b`, mas não em ambos): "
            "`a ^ b == {1, 2, 5, 6}`. O operador `&` calcula a **interseção**: `a & {2, 3} == {2, 3}`. "
            "O operador `|` realiza a **união**: `{1, 2, 5, 6} | {2, 3} == {1, 2, 3, 5, 6}`. Aplicando `sorted()`, "
            "obtém-se `[1, 2, 3, 5, 6]`. B esquece o `3` vindo da interseção; C corresponde apenas a `a & b`; "
            "D inclui indevidamente o `4`."
        ),
    },
    {
        "id": "q-ti-014",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Estruturas nativas Python e tabelas hash",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Analise as assertivas a seguir sobre as estruturas de dados nativas do Python (versões 3.10+):

I. A partir do Python 3.7, a linguagem garante oficialmente que objetos `dict` preservam a ordem de inserção das chaves.
II. A verificação de pertinência `chave in meu_dict` possui complexidade média `O(1)` e pior caso `O(n)`, por ser baseada em tabela hash.
III. O acesso arbitrário a um elemento no meio de um `collections.deque` (por exemplo, `dq[len(dq) // 2]`) ocorre em tempo constante `O(1)`.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "I está correta: desde o Python 3.7, a preservação da ordem de inserção em `dict` faz parte da "
            "especificação da linguagem. II está correta: `dict` (e `set`) usam tabela hash, garantindo `O(1)` "
            "no caso médio e `O(n)` no pior caso (colisões extremas). III está **incorreta**: `collections.deque` "
            "é uma lista duplamente encadeada de blocos, oferecendo `O(1)` apenas nas extremidades; acesso "
            "indexado ao meio tem complexidade **`O(n)`**."
        ),
    },
    {
        "id": "q-ti-015",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Pilhas, Filas e Heap (heapq)",
        "difficulty": "Fácil",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Associe corretamente as estruturas de dados às suas aplicações clássicas e características em Python:

1. Verificação de balanceamento de parênteses/chaves e mecanismo de desfazer (*undo*).
2. Percurso em largura (BFS) em grafos ou árvores, nível por nível.
3. Retirada contínua do menor elemento de prioridade em tempo `O(log n)` com o módulo nativo `heapq`.

As estruturas correspondentes a 1, 2 e 3 são, respectivamente:""",
        "options": {
            "A": "Fila (FIFO), Pilha (LIFO) e Tabela Hash.",
            "B": "Pilha (LIFO), Fila (FIFO) e Min-Heap (Fila de Prioridade).",
            "C": "Árvore AVL, Pilha (LIFO) e Max-Heap.",
            "D": "Pilha (LIFO), Lista Encadeada Simples e Busca Binária.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. (1) Validação de delimitadores aninhados e *undo* seguem política **LIFO (Pilha)**. "
            "(2) A busca em largura (**BFS**) visita nós nível por nível utilizando uma **Fila (FIFO)**. "
            "(3) O módulo padrão `heapq` implementa uma **Min-Heap** binária sobre `list`, com `heappush` e "
            "`heappop` em `O(log n)` e consulta ao menor item em `O(1)`. As demais alternativas invertem as "
            "políticas LIFO/FIFO ou citam Max-Heap/estruturas incompatíveis."
        ),
    },
    {
        "id": "q-ti-016",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Árvore Binária de Busca (BST) e percursos",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Os elementos `[40, 20, 60, 10, 30, 50, 70]` são inseridos, exatamente nessa ordem, em uma **Árvore Binária de Busca (BST)** inicialmente vazia (sem algoritmo de rebalanceamento).

Sobre essa árvore, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O percurso em **pré-ordem** produzirá a sequência `10, 20, 30, 40, 50, 60, 70`.",
            "B": "O percurso em **pós-ordem** visitará a raiz `40` como primeiro elemento.",
            "C": "O percurso **em-ordem (in-order)** produzirá a sequência ordenada `10, 20, 30, 40, 50, 60, 70`, mas uma BST sem balanceamento tem busca de pior caso `O(n)`.",
            "D": "Qualquer BST garante busca em `O(log n)` no pior caso, independentemente da ordem de inserção das chaves.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. Em qualquer Árvore Binária de Busca (BST), o percurso **em-ordem** (Esquerda → Raiz → "
            "Direita) visita as chaves em ordem estritamente crescente (`10, 20, 30, 40, 50, 60, 70`). Entretanto, "
            "como não há balanceamento (AVL/Rubro-Negra), se as chaves fossem inseridas já ordenadas a árvore "
            "degeneraria em uma lista linear de altura `n`, levando a busca no pior caso para **`O(n)`**. "
            "A confunde pré-ordem (`40, 20, 10, 30, 60, 50, 70`) com em-ordem; B erra pois pós-ordem visita a "
            "raiz por **último**; D ignora a degeneração da BST não balanceada."
        ),
    },
    {
        "id": "q-ti-017",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Busca Binária",
        "difficulty": "Fácil",
        "style_tag": "Código Python",
        "stem": r"""Analise a implementação iterativa de busca binária abaixo:

```python
def busca_binaria(arr: list[int], alvo: int) -> tuple[int, int]:
    esq, dir_, passos = 0, len(arr) - 1, 0
    while esq <= dir_:
        passos += 1
        meio = (esq + dir_) // 2
        if arr[meio] == alvo:
            return meio, passos
        if arr[meio] < alvo:
            esq = meio + 1
        else:
            dir_ = meio - 1
    return -1, passos

print(busca_binaria([5, 12, 18, 25, 31, 40, 52], 40))
```

Qual será a saída exibida?""",
        "options": {
            "A": "(5, 2)",
            "B": "(5, 3)",
            "C": "(4, 2)",
            "D": "(-1, 3)",
        },
        "answer": "A",
        "explanation": (
            "A lista tem 7 elementos (índices `0` a `6`). "
            "Passo 1: `esq=0, dir_=6` -> `meio = 3`, `arr[3] == 25 < 40` -> atualiza `esq = 4`. "
            "Passo 2: `esq=4, dir_=6` -> `meio = 5`, `arr[5] == 40 == alvo` -> retorna `(5, 2)`! "
            "Assim, o índice é `5` e o número de passos (iterações) é `2`. As demais alternativas erram o "
            "índice ou a contagem de iterações."
        ),
    },
    {
        "id": "q-ti-018",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Algoritmos de ordenação e complexidade",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Comparando os algoritmos clássicos de ordenação **Merge Sort**, **Quick Sort**, **Selection Sort** e **Insertion Sort**, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O Quick Sort garante complexidade `O(n log n)` no pior caso e é sempre um algoritmo estável.",
            "B": "O Selection Sort apresenta complexidade `O(n)` no melhor caso (vetor já ordenado) e é estável.",
            "C": "O Merge Sort garante complexidade `O(n log n)` mesmo no pior caso e é estável, porém requer espaço auxiliar `O(n)` na implementação padrão em vetores.",
            "D": "O Insertion Sort tem pior caso `O(n log n)` e é inadequado para vetores pequenos ou quase ordenados.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. O Merge Sort divide e intercala de forma determinística, garantindo `O(n log n)` no "
            "melhor, médio e pior casos, sendo estável, ao custo de `O(n)` de memória auxiliar para intercalação. "
            "A está errada: Quick Sort tem pior caso **`O(n²)`** e não é estável na forma clássica in-place. "
            "B está errada: Selection Sort é **`O(n²)` em todos os casos** e não é estável. D está errada: "
            "Insertion Sort tem pior caso `O(n²)`, melhor caso `O(n)` e é justamente excelente para vetores "
            "pequenos ou quase ordenados (motivo pelo qual integra o Timsort)."
        ),
    },
    {
        "id": "q-ti-019",
        "discipline": "ti",
        "module_id": "ti-02",
        "topic": "Timsort, list.sort() e sorted() em Python",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Sobre a ordenação nativa do Python (`list.sort()` e `sorted()`), analise as assertivas a seguir:

I. O algoritmo padrão utilizado pelo Python é o **Timsort**, um algoritmo híbrido baseado em Merge Sort e Insertion Sort, com pior caso `O(n log n)` e melhor caso `O(n)`.
II. A ordenação nativa do Python é **estável**, preservando a ordem relativa original de elementos cujas chaves de comparação são iguais.
III. O método `lista.sort()` retorna uma nova lista ordenada sem modificar a lista original.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "I está correta: Timsort combina detecção de subsequências ordenadas (*runs*), Insertion Sort e "
            "Merge Sort, atingindo `O(n)` em dados já ordenados e `O(n log n)` no pior caso. II está correta: "
            "a estabilidade é garantida pela especificação do Python. III está **incorreta**: `lista.sort()` "
            "ordena a lista **in-place** e retorna **`None`**; quem retorna uma nova lista preservando o "
            "iterável original é a função embutida `sorted()`."
        ),
    },

    # =========================================================================
    # MÓDULO TI-03 — POO EM PYTHON, SOLID E PADRÕES GOF (q-ti-020 a q-ti-028)
    # =========================================================================
    {
        "id": "q-ti-020",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Herança múltipla, MRO (C3) e super()",
        "difficulty": "Difícil",
        "style_tag": "Código Python",
        "stem": r"""Analise a hierarquia de classes com herança múltipla (problema do diamante) em Python 3:

```python
class A:
    def f(self) -> str:
        return "A"

class B(A):
    def f(self) -> str:
        return "B-" + super().f()

class C(A):
    def f(self) -> str:
        return "C-" + super().f()

class D(B, C):
    def f(self) -> str:
        return "D-" + super().f()

print(D().f())
```

Considerando o algoritmo de Linearização C3 (MRO) e o comportamento cooperativo de `super()`, qual será a saída?""",
        "options": {
            "A": "D-B-A",
            "B": "D-B-A-C-A",
            "C": "D-B-C-A",
            "D": "D-C-B-A",
        },
        "answer": "C",
        "explanation": (
            "Pela Linearização C3, a MRO de `D` é `D -> B -> C -> A -> object` (a base comum `A` só aparece "
            "após todas as subclasses que herdam dela, preservando `B` antes de `C`). Como `super()` sempre "
            "delega para a **próxima classe na MRO da instância (`D`)**, `D.f()` chama `B.f()`, cujo `super().f()` "
            "chama **`C.f()`** (e não `A.f()`), cujo `super().f()` enfim chama `A.f()`. Resultado: **`D-B-C-A`**."
        ),
    },
    {
        "id": "q-ti-021",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Atributos de classe vs instância, @classmethod e @staticmethod",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Observe o código Python abaixo:

```python
class Curso:
    alunos = []

    def __init__(self, nome: str) -> None:
        self.nome = nome

    def matricular(self, aluno: str) -> None:
        self.alunos.append(aluno)

c1 = Curso("ADS")
c2 = Curso("SI")
c1.matricular("Ana")
c2.matricular("Bruno")
print(c1.alunos, len(c2.alunos))
```

Qual será a saída exibida?""",
        "options": {
            "A": "['Ana'] 1",
            "B": "['Ana', 'Bruno'] 2",
            "C": "['Ana'] 2",
            "D": "AttributeError: 'Curso' object has no attribute 'alunos'",
        },
        "answer": "B",
        "explanation": (
            "`alunos = []` foi definido no corpo da classe como **atributo de classe mutável**, compartilhado "
            "entre todas as instâncias. Como `self.alunos.append(...)` muta a lista existente em vez de criar "
            "um atributo na instância, tanto `c1` quanto `c2` modificam a mesma lista, resultando em "
            "`['Ana', 'Bruno'] 2`. Para isolar cada objeto, deve-se declarar `self.alunos = []` dentro de `__init__`."
        ),
    },
    {
        "id": "q-ti-022",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Encapsulamento, name mangling e @property",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Considere a classe abaixo em Python 3:

```python
class Cofre:
    def __init__(self, segredo: int) -> None:
        self.__segredo = segredo

    @property
    def dobro(self) -> int:
        return self.__segredo * 2

c = Cofre(21)
print(c.dobro, c._Cofre__segredo, hasattr(c, "__segredo"))
```

Qual será a saída gerada?""",
        "options": {
            "A": "42 21 False",
            "B": "42 21 True",
            "C": "AttributeError: 'Cofre' object has no attribute '_Cofre__segredo'",
            "D": "42 None False",
        },
        "answer": "A",
        "explanation": (
            "Atributos iniciados com duplo sublinhado (`__segredo`, sem duplo sublinhado no fim) sofrem "
            "**name mangling** pelo interpretador, sendo renomeados internamente para `_Cofre__segredo`. "
            "Portanto, `c.dobro` retorna `42`, `c._Cofre__segredo` acessa `21` sem erro e `hasattr(c, '__segredo')` "
            "retorna **`False`**. Isso demonstra que `__` evita colisões em subclasses, mas não cria privacidade "
            "absoluta."
        ),
    },
    {
        "id": "q-ti-023",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Dataclasses e dunder methods",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Analise o uso de `@dataclass` no código a seguir:

```python
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Ponto:
    x: int
    y: int
    tags: tuple[str, ...] = field(default_factory=tuple)

p1 = Ponto(2, 3)
p2 = Ponto(2, 3)
conjunto = {p1, p2}
print(p1 == p2, len(conjunto))
```

Qual será a saída impressa no console?""",
        "options": {
            "A": "False 2",
            "B": "True 2",
            "C": "True 1",
            "D": "TypeError: unhashable type: 'Ponto'",
        },
        "answer": "C",
        "explanation": (
            "`@dataclass(frozen=True)` gera automaticamente `__init__`, `__repr__`, `__eq__` (comparação por "
            "valor dos campos) e, por ser congelada (`frozen=True` com todos os campos hashables — `int` e `tuple` "
            "de `str`), também gera **`__hash__`**. Assim, `p1 == p2` é `True`, `hash(p1) == hash(p2)` e o "
            "`set` elimina a duplicata, resultando em `len(conjunto) == 1`. Se `frozen=False`, o código "
            "lançaria `TypeError: unhashable type: 'Ponto'`."
        ),
    },
    {
        "id": "q-ti-024",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Classes Abstratas (abc.ABC e @abstractmethod)",
        "difficulty": "Fácil",
        "style_tag": "Código Python",
        "stem": r"""Considere o código abaixo utilizando o módulo `abc`:

```python
from abc import ABC, abstractmethod

class Base(ABC):
    @abstractmethod
    def executar(self) -> str:
        ...

class FilhaIncompleta(Base):
    def outro(self) -> str:
        return "ok"

class SemAbstrato(ABC):
    def falar(self) -> str:
        return "ola"
```

Ao tentar executar `SemAbstrato().falar()` e `FilhaIncompleta()`, o que ocorre respectivamente?""",
        "options": {
            "A": "Ambas lançam `TypeError`, pois nenhuma classe que herda de `ABC` pode ser instanciada.",
            "B": "`SemAbstrato().falar()` retorna `'ola'` normalmente; `FilhaIncompleta()` lança `TypeError` por não implementar o método abstrato `executar`.",
            "C": "`SemAbstrato()` lança `TypeError`; `FilhaIncompleta()` instancia normalmente e só falha se `executar()` for chamado.",
            "D": "Ambas instanciam normalmente, pois `@abstractmethod` em Python atua apenas como comentário de documentação.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Em Python, herdar de `abc.ABC` só impede a instanciação quando a classe possui pelo "
            "menos um método decorado com `@abstractmethod` ainda não implementado. Logo, `SemAbstrato` (sem "
            "métodos abstratos) pode ser instanciada normalmente retornando `'ola'`, enquanto `FilhaIncompleta()` "
            "lança `TypeError: Can't instantiate abstract class FilhaIncompleta...` no momento da instanciação."
        ),
    },
    {
        "id": "q-ti-025",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Princípios SOLID (OCP e DIP)",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Em um sistema de emissão de certificados do IFFar, a classe `GeradorCertificado` instancia diretamente `ConexaoPostgres()` dentro do seu construtor e possui um método `exportar(formato)` com uma longa cadeia `if formato == "pdf": ... elif formato == "html": ...` que precisa ser editada toda vez que um novo formato de arquivo é solicitado.

Quais princípios SOLID estão sendo violados diretamente nesse desenho?""",
        "options": {
            "A": "DIP (Inversão de Dependência) e OCP (Aberto/Fechado).",
            "B": "LSP (Substituição de Liskov) e ISP (Segregação de Interface).",
            "C": "Apenas SRP (Responsabilidade Única), pois usar `if/elif` nunca viola o OCP.",
            "D": "Apenas LSP, pois `ConexaoPostgres` deveria herdar de `GeradorCertificado`.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Instanciar a implementação concreta `ConexaoPostgres()` dentro de um módulo de alto "
            "nível viola o **DIP** (deveria depender de uma abstração `ABC`/`Protocol` injetada no construtor). "
            "Precisar modificar o código interno de `exportar()` a cada novo formato viola o **OCP** (entidades "
            "devem estar abertas para extensão e fechadas para modificação — por exemplo, usando polimorfismo ou "
            "Strategy). B, C e D associam incorretamente os princípios descritos."
        ),
    },
    {
        "id": "q-ti-026",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Princípios SOLID (SRP, LSP, ISP)",
        "difficulty": "Difícil",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Analise as assertivas sobre os princípios SOLID na engenharia de software orientada a objetos:

I. O Princípio da Substituição de Liskov (LSP) estabelece que objetos de uma superclasse devem poder ser substituídos por objetos de suas subclasses sem quebrar a corretude ou as expectativas contratuais do programa.
II. O Princípio da Segregação de Interface (ISP) preconiza que é preferível manter várias interfaces pequenas e específicas a uma única interface genérica que obrigue clientes a implementarem métodos de que não precisam.
III. O Princípio da Responsabilidade Única (SRP) determina que cada classe de um sistema deve conter exatamente um único método público.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "I está correta: definição precisa de LSP (Barbara Liskov) — por exemplo, uma subclasse lançar "
            "`NotImplementedError` em um método herdado quebra o contrato da superclasse. II está correta: ISP "
            "combate 'interfaces gordas'. III está **incorreta**: SRP significa ter **um único motivo para mudar** "
            "(alta coesão em torno de uma responsabilidade/ator), e **não** ter apenas um método na classe."
        ),
    },
    {
        "id": "q-ti-027",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Padrões GoF Estruturais (Adapter, Facade, Decorator, Proxy)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Uma equipe precisa integrar uma biblioteca legada de assinatura digital cuja interface (`assinar_xml_v1`) é incompatível com o contrato moderno (`Assinador.assinar`) esperado pela aplicação Python. Em paralelo, outra frente precisa oferecer uma única interface simplificada para orquestrar chamadas a cinco subsistemas distintos (autenticação, validação, PDF, carimbo de tempo e arquivamento).

Os padrões de projeto GoF **estruturais** mais adequados para o primeiro e o segundo cenário são, respectivamente:""",
        "options": {
            "A": "Facade e Adapter.",
            "B": "Decorator e Proxy.",
            "C": "Adapter e Facade.",
            "D": "Proxy e Composite.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. O padrão **Adapter** converte a interface de uma classe existente em outra interface "
            "esperada pelo cliente, permitindo que componentes incompatíveis trabalhem juntos. Já o padrão "
            "**Facade** fornece uma interface unificada e de alto nível que simplifica o acesso a um conjunto "
            "complexo de subsistemas. A inverte a ordem; B e D trazem padrões com outros propósitos (Decorator "
            "adiciona responsabilidades dinamicamente; Proxy controla acesso/cache; Composite representa árvores "
            "parte-todo)."
        ),
    },
    {
        "id": "q-ti-028",
        "discipline": "ti",
        "module_id": "ti-03",
        "topic": "Padrões GoF Criacionais e Comportamentais",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""A respeito dos padrões de projeto GoF criacionais e comportamentais, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O padrão **Strategy** (comportamental) encapsula uma família de algoritmos intercambiáveis via composição, permitindo alterná-los em tempo de execução sem alterar o contexto cliente.",
            "B": "O padrão **Observer** é classificado como padrão criacional, sendo responsável por instanciar famílias de objetos relacionados sem acoplar às classes concretas.",
            "C": "O padrão **Template Method** baseia-se estritamente em composição de funções, enquanto o **Strategy** exige herança obrigatória para sobrescrever etapas fixas de um algoritmo.",
            "D": "O padrão **Builder** é um padrão estrutural que adiciona comportamentos a um objeto dinamicamente sem recorrer à criação de subclasses.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. **Strategy** é comportamental e permite trocar algoritmos dinamicamente via composição "
            "(em Python, facilmente implementado com `Callable` ou protocolos). B está incorreta: Observer é "
            "**comportamental** (notificação um-para-muitos), e criar famílias de objetos relacionados é papel "
            "do **Abstract Factory** (criacional). C inverte Strategy (composição) e Template Method (herança). "
            "D mistura Builder (criacional para construção passo a passo) com a definição de Decorator (estrutural)."
        ),
    },

    # =========================================================================
    # MÓDULO TI-04 — WEB, APIS PYTHON E FRONT-END (q-ti-029 a q-ti-038)
    # =========================================================================
    {
        "id": "q-ti-029",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "Protocolo HTTP: métodos, segurança e idempotência",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""A respeito dos métodos (verbos) do protocolo HTTP segundo a especificação RFC 9110, analise as assertivas:

I. Os métodos `GET`, `HEAD` e `OPTIONS` são considerados **seguros** (*safe*) e **idempotentes**.
II. Os métodos `PUT` e `DELETE` não são seguros, porém são **idempotentes** quanto ao estado resultante no servidor.
III. O método `POST` é idempotente por definição, pois repetir a mesma requisição `POST /pedidos` produz obrigatoriamente apenas um recurso no servidor.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "I correta: `GET`, `HEAD` e `OPTIONS` não alteram o estado do servidor (seguros) e podem ser "
            "repetidos sem efeitos colaterais adicionais (idempotentes). II correta: `PUT` (substituição integral) "
            "e `DELETE` (remoção) modificam o estado (não seguros), mas executá-los N vezes deixa o servidor no "
            "mesmo estado final que 1 execução (idempotentes). III **incorreta**: `POST` **NÃO** é idempotente "
            "por especificação — repetir `POST /pedidos` tende a criar múltiplos pedidos."
        ),
    },
    {
        "id": "q-ti-030",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "Códigos de Status HTTP",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Um usuário **já autenticado** com JWT válido tenta acessar o endpoint `DELETE /api/v1/usuarios/99`, reservado exclusivamente a administradores, e tem seu acesso negado. Em seguida, outro cliente envia `POST /api/v1/alunos` com JSON bem formado, mas com o campo `cpf` violando a regra de validação semântica do Pydantic no FastAPI.

Os códigos de status HTTP mais adequados para a primeira e a segunda resposta são, respectivamente:""",
        "options": {
            "A": "401 Unauthorized e 404 Not Found.",
            "B": "403 Forbidden e 422 Unprocessable Entity.",
            "C": "401 Unauthorized e 409 Conflict.",
            "D": "403 Forbidden e 502 Bad Gateway.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Quando o cliente **já está autenticado** mas não tem permissão/papel para a operação, "
            "retorna-se **`403 Forbidden`** (`401 Unauthorized` é para falha/ausência de autenticação). Quando "
            "o corpo JSON é sintaticamente válido mas falha na validação de esquema/regras do Pydantic no FastAPI, "
            "o status padrão retornado é **`422 Unprocessable Entity`** (Unprocessable Content). A, C e D "
            "confundem 401/403 ou trazem códigos incompatíveis."
        ),
    },
    {
        "id": "q-ti-031",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "CORS e Same-Origin Policy",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Uma SPA React hospedada em `https://portal.iffar.edu.br` faz uma requisição `PUT` com cabeçalho `Authorization: Bearer ...` para a API FastAPI em `https://api.iffar.edu.br`. O navegador dispara automaticamente uma requisição prévia antes do `PUT`.

Sobre o mecanismo de **CORS** (*Cross-Origin Resource Sharing*) nesse cenário, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O navegador envia uma requisição *preflight* usando o método `OPTIONS` e verifica os cabeçalhos retornados pelo servidor (como `Access-Control-Allow-Origin` e `Access-Control-Allow-Methods`) antes de liberar a requisição `PUT`.",
            "B": "Não há diferença de origem entre `portal.iffar.edu.br` e `api.iffar.edu.br`, pois ambos compartilham o mesmo domínio raiz e o mesmo protocolo HTTPS.",
            "C": "O CORS é um firewall de rede executado no servidor que bloqueia requisições originadas de ferramentas CLI como `curl` e Postman.",
            "D": "Para permitir cookies ou credenciais entre origens distintas com segurança, deve-se configurar `Access-Control-Allow-Origin: *` junto com `Access-Control-Allow-Credentials: true`.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Subdomínios diferentes (`portal.` vs `api.`) configuram **origens distintas** (origem = "
            "esquema + host exato + porta), invalidando B. Como `PUT` com header `Authorization` não é uma "
            "requisição simples, o navegador dispara um *preflight* `OPTIONS`. C está errada porque o CORS é "
            "imposto pelo **navegador** (clientes CLI como `curl` ignoram CORS). D está errada: a especificação "
            "CORS **proíbe** combinar wildcard `*` com `Access-Control-Allow-Credentials: true` (deve-se informar "
            "a origem explícita)."
        ),
    },
    {
        "id": "q-ti-032",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "Django e arquitetura MVT vs MVC",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""No framework web Python **Django**, adota-se o padrão arquitetural **MVT** (*Model-View-Template*). Comparando o MVT do Django com o padrão clássico **MVC** (*Model-View-Controller*), assinale a correspondência CORRETA.""",
        "options": {
            "A": "A **View** do Django corresponde à **View** do MVC, responsável unicamente pela marcação HTML, enquanto o **Template** atua como o **Controller**.",
            "B": "O **Model** do Django substitui o **Controller** do MVC, executando o roteamento de URLs e middlewares HTTP.",
            "C": "A **View** do Django desempenha o papel equivalente ao **Controller** do MVC (recebe a requisição, aciona Models/regras e retorna a resposta), enquanto o **Template** equivale à **View** do MVC (camada de apresentação).",
            "D": "O Django não possui camada equivalente a Model, delegando integralmente a modelagem de dados a templates Jinja2.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. No Django, o roteador interno (`urls.py`) direciona a requisição à **View** (função ou "
            "Class-Based View), que equivale conceitualmente ao **Controller** do MVC; o **Template** cuida da "
            "apresentação HTML (equivalente à **View** do MVC); e o **Model** representa os dados e regras via "
            "Django ORM. A, B e D invertem os papéis clássicos do MVT."
        ),
    },
    {
        "id": "q-ti-033",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "FastAPI, Pydantic e Injeção de Dependências",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Analise o endpoint FastAPI abaixo:

```python
from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class NotaInput(BaseModel):
    aluno: str = Field(min_length=2)
    valor: float = Field(ge=0.0, le=10.0)

def obter_semestre() -> str:
    return "2026/2"

@app.post("/notas", status_code=201)
async def lancar_nota(dados: NotaInput, semestre: str = Depends(obter_semestre)):
    return {"aluno": dados.aluno, "valor": dados.valor, "semestre": semestre}
```

Sobre o comportamento desse código no FastAPI, assinale a alternativa CORRETA.""",
        "options": {
            "A": "Se o cliente enviar `{\"aluno\": \"Ana\", \"valor\": 12.5}`, o FastAPI aceitará a requisição e truncará `valor` automaticamente para `10.0`.",
            "B": "O parâmetro `semestre` será esperado como campo obrigatório no corpo JSON da requisição, ignorando a função `obter_semestre`.",
            "C": "Se o cliente enviar `{\"aluno\": \"Ana\", \"valor\": 9.5}`, o FastAPI injetará `semestre = '2026/2'` via `Depends`, validará o payload pelo Pydantic e responderá com status `201`.",
            "D": "Por utilizar `async def`, o endpoint exige exclusivamente um servidor WSGI como o Waitress, sendo incompatível com o Uvicorn.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. O FastAPI valida automaticamente o JSON contra o modelo `NotaInput` (rejeitando `valor=12.5` "
            "com HTTP `422 Unprocessable Entity`, o que invalida A), resolve `Depends(obter_semestre)` por injeção "
            "de dependência (invalidando B) e retorna status `201` com o JSON serializado. D está incorreta: "
            "FastAPI é construído sobre **ASGI** (Starlette) e roda nativamente em servidores ASGI como **Uvicorn** "
            "e Hypercorn."
        ),
    },
    {
        "id": "q-ti-034",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "Comparativo Django, Flask e FastAPI",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Analise as assertivas comparando os frameworks web Python **Django**, **Flask** e **FastAPI**:

I. O Django adota a filosofia *batteries included*, oferecendo nativamente ORM, sistema de migrações, painel administrativo (Admin) e proteção contra CSRF.
II. O Flask é um microframework minimalista que utiliza **Blueprints** para organizar aplicações em módulos reutilizáveis, deixando a escolha do ORM (como SQLAlchemy) a critério do desenvolvedor.
III. O FastAPI gera documentação interativa OpenAPI (Swagger UI e ReDoc) automaticamente a partir das assinaturas de rotas e modelos Pydantic, operando nativamente sobre ASGI.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Todas as três assertivas estão rigorosamente corretas: I sintetiza o ecossistema completo do Django; "
            "II descreve a filosofia minimalista e os Blueprints do Flask; III descreve corretamente a geração "
            "automática de OpenAPI/Swagger UI + ReDoc e a arquitetura ASGI nativa do FastAPI."
        ),
    },
    {
        "id": "q-ti-035",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "APIs RESTful vs GraphQL",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Uma equipe avalia adotar **GraphQL** em substituição parcial a uma API **REST** tradicional para um aplicativo móvel com banda limitada que atualmente precisa fazer 4 chamadas REST encadeadas para montar uma tela (*under-fetching*) e recebe dezenas de campos desnecessários em cada resposta (*over-fetching*).

Sobre REST e GraphQL, assinale a alternativa CORRETA.""",
        "options": {
            "A": "GraphQL resolve *over-fetching* e *under-fetching* permitindo que o cliente especifique exatamente os campos e relacionamentos desejados em uma consulta tipada sobre um único endpoint, usando Queries, Mutations e Subscriptions.",
            "B": "GraphQL substitui o banco de dados relacional por um banco de grafos interno, eliminando a necessidade de SQL ou ORM no back-end.",
            "C": "Em APIs RESTful, a restrição *stateless* exige que o servidor mantenha na memória RAM o histórico de navegação de cada cliente entre requisições consecutivas.",
            "D": "GraphQL simplifica drasticamente o cache HTTP nativo baseado em URL em comparação ao `GET` de APIs REST, pois todas as operações utilizam URLs distintas por campo.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. GraphQL oferece schema fortemente tipado, endpoint único e operações de leitura "
            "(`Query`), escrita (`Mutation`) e tempo real (`Subscription`), permitindo ao cliente solicitar "
            "exatamente os dados necessários em uma única viagem de rede. B é um mito clássico (GraphQL é "
            "camada de API, agnóstica ao banco). C inverte o conceito de *stateless* (o servidor NÃO guarda "
            "estado de sessão do cliente). D inverte o trade-off real: cache HTTP nativo é mais simples em "
            "REST (`GET` + URI) do que em GraphQL (`POST /graphql`)."
        ),
    },
    {
        "id": "q-ti-036",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "Arquitetura em camadas e Microsserviços",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Sobre arquitetura em camadas e arquitetura de microsserviços no desenvolvimento de sistemas web modernos, assinale a alternativa CORRETA.""",
        "options": {
            "A": "Na arquitetura de microsserviços, a boa prática recomendada é que todos os serviços leiam e gravem diretamente nas mesmas tabelas de um único banco relacional centralizado para evitar comunicação via API.",
            "B": "Microsserviços possibilitam implantação independente e escalabilidade granular por domínio de negócio, preferindo o padrão *Database per Service*, mas introduzem maior complexidade distribuída (rede, consistência eventual e observabilidade).",
            "C": "A arquitetura em camadas proíbe a separação entre regras de domínio e persistência de dados, exigindo que consultas SQL fiquem embutidas diretamente nas views HTTP.",
            "D": "Microsserviços eliminam totalmente a latência de chamadas remotas e simplificam transações distribuídas ACID em comparação a um monolito modular.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. O padrão *Database per Service* garante baixo acoplamento e deploy independente nos "
            "microsserviços, ao preço de complexidade operacional distribuída (latência de rede, mensageria, "
            "consistência eventual/Sagas, tracing). A descreve um anti-padrão clássico (banco compartilhado acopla "
            "todos os serviços); C descreve o oposto da arquitetura em camadas; D afirma exatamente o contrário "
            "da realidade de sistemas distribuídos."
        ),
    },
    {
        "id": "q-ti-037",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "HTML5 Semântico e CSS3 (Box Model, Flexbox e Grid)",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Considere um cartão HTML estilizado com as seguintes propriedades CSS:

```css
.card {
  box-sizing: content-box;
  width: 300px;
  padding: 20px;
  border: 5px solid #1e293b;
}
```

Considerando o Box Model do CSS3 e os sistemas de layout modernos, assinale a alternativa CORRETA.""",
        "options": {
            "A": "A largura total renderizada da caixa `.card` (conteúdo + padding + borda) será de **300px**, pois `content-box` já inclui padding e borda dentro de `width`.",
            "B": "A largura total renderizada da caixa `.card` será de **350px** (`300 + 20*2 + 5*2`); para que a largura total permanecesse em `300px`, deveria ser usado `box-sizing: border-box`.",
            "C": "No CSS3, o Flexbox (`display: flex`) é projetado para controle **bidimensional** simultâneo de linhas e colunas, enquanto o CSS Grid (`display: grid`) é estritamente **unidimensional**.",
            "D": "Em termos de especificidade CSS, um seletor de classe (`.card`) possui precedência superior à de um seletor de identificador (`#card`).",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Com `box-sizing: content-box` (padrão), `width` aplica-se apenas ao conteúdo, somando "
            "padding esquerdo/direito (`40px`) e borda esquerda/direita (`10px`), totalizando **`350px`**. Com "
            "`border-box`, `padding` e `border` ficam incluídos dentro dos `300px`. A erra o comportamento de "
            "`content-box`; C inverte Flexbox (**unidimensional**) com CSS Grid (**bidimensional**); D erra a "
            "especificidade (`#id` vence `.classe`)."
        ),
    },
    {
        "id": "q-ti-038",
        "discipline": "ti",
        "module_id": "ti-04",
        "topic": "JavaScript ES6+, Event Loop e Fetch API",
        "difficulty": "Difícil",
        "style_tag": "Código JavaScript",
        "stem": r"""Analise o comportamento do trecho JavaScript (ES6+) abaixo executado em um navegador moderno:

```javascript
async function consultar(url) {
  try {
    const resp = await fetch(url);
    return resp.ok ? "SUCESSO" : `HTTP_${resp.status}`;
  } catch (e) {
    return "ERRO_CATCH";
  }
}
```

Suponha que o servidor esteja acessível na rede, porém o recurso solicitado não exista e o servidor responda com status **HTTP 404 Not Found**. Qual valor será resolvido pela Promise retornada por `consultar(url)`?""",
        "options": {
            "A": "`\"ERRO_CATCH\"`, pois a Fetch API rejeita automaticamente a Promise para qualquer status `4xx` ou `5xx`.",
            "B": "`\"HTTP_404\"`, pois a Fetch API só rejeita a Promise em falhas de rede/conexão/CORS, resolvendo respostas `404` com `resp.ok === false`.",
            "C": "`\"SUCESSO\"`, pois qualquer resposta recebida do servidor define `resp.ok` como `true`.",
            "D": "`undefined`, pois funções `async` em JavaScript não retornam Promises quando usam `try/catch`.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Esta é uma das pegadinhas mais famosas de JavaScript moderno: a `fetch()` **NÃO rejeita** "
            "a Promise para códigos de erro HTTP (`404`, `500`, etc.) — ela só rejeita em falhas de rede, DNS, "
            "abort ou bloqueio de CORS. Para um `404`, a Promise resolve normalmente com `resp.ok === false` "
            "(pois `resp.ok` é `true` apenas para status `200–299`) e `resp.status === 404`, retornando "
            "`'HTTP_404'`. A, C e D contradizem a especificação da Fetch API e de funções `async`."
        ),
    },

    # =========================================================================
    # MÓDULO TI-05 — BANCO DE DADOS, SQL, ORM E NOSQL (q-ti-039 a q-ti-048)
    # =========================================================================
    {
        "id": "q-ti-039",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "Modelagem ER (MER/DER) e mapeamento relacional",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Durante a modelagem conceitual (MER/DER) do sistema acadêmico do IFFar, definiu-se que:
1. Um `Aluno` pode cursar várias `Disciplinas` e cada `Disciplina` pode ter vários `Alunos` (`N:N`), registrando a `nota_final` de cada matrícula.
2. Cada `Servidor` pode possuir zero, um ou vários `telefones` (atributo multivalorado).

Na conversão correta para o **modelo relacional**, como esses dois elementos devem ser representados?""",
        "options": {
            "A": "O relacionamento `N:N` exige uma tabela associativa (ex.: `Matriculas`) contendo as chaves estrangeiras de `Aluno` e `Disciplina` mais `nota_final`; o atributo multivalorado `telefones` deve gerar uma tabela própria com chave estrangeira para `Servidor`.",
            "B": "Adiciona-se a chave estrangeira `disciplina_id` dentro de `Aluno` para resolver `N:N` e armazena-se uma lista separada por vírgulas na coluna `telefones` de `Servidor` para manter a 1FN.",
            "C": "Cria-se apenas uma tabela `Aluno_Disciplina` fundindo todos os atributos de `Aluno` e `Disciplina`, e colunas `tel1`, `tel2`, `tel3` em `Servidor`.",
            "D": "Relacionamentos `N:N` são resolvidos exclusivamente com chave estrangeira no lado de maior volume, dispensando tabela associativa.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. No mapeamento ER → Relacional, todo relacionamento **`N:N`** origina uma **tabela "
            "associativa** (com as FKs de ambas as entidades e eventuais atributos do relacionamento, como "
            "`nota_final`), e todo **atributo multivalorado** origina uma tabela separada ligada por FK à entidade "
            "proprietária, satisfazendo a 1FN (atomicidade). B e C violam a 1FN (listas separadas por vírgula / "
            "grupos repetitivos) e modelam mal `N:N`; D confunde `N:N` com `1:N`."
        ),
    },
    {
        "id": "q-ti-040",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "Normalização (1FN, 2FN, 3FN e BCNF)",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Considere a relação abaixo já na Primeira Forma Normal (1FN), com chave primária composta `(id_pedido, id_produto)`:

`ItensPedido(id_pedido, id_produto, quantidade, nome_produto, id_categoria, nome_categoria)`

Sabendo que valem as dependências funcionais:
- `(id_pedido, id_produto) -> quantidade`
- `id_produto -> nome_produto, id_categoria`
- `id_categoria -> nome_categoria`

Assinale a alternativa CORRETA sobre o estado de normalização dessa relação.""",
        "options": {
            "A": "A relação já está na 2FN, mas viola apenas a 3FN devido à dependência transitiva `id_categoria -> nome_categoria`.",
            "B": "A relação viola a **2FN**, pois `nome_produto` e `id_categoria` possuem **dependência funcional parcial** apenas de `id_produto` (parte da PK composta), além de apresentar dependência transitiva `id_produto -> id_categoria -> nome_categoria` (violação de 3FN).",
            "C": "A relação está na BCNF, pois todos os seus atributos são atômicos e a chave primária é composta.",
            "D": "Para atingir a 2FN, basta adicionar um atributo multivalorado contendo todos os produtos do pedido em uma única coluna.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Como a chave primária é **composta** `(id_pedido, id_produto)` e atributos não chave "
            "(`nome_produto`, `id_categoria`) dependem apenas de parte da chave (`id_produto`), há **dependência "
            "funcional parcial**, violando a **2FN**. Além disso, `id_categoria -> nome_categoria` configura "
            "**dependência transitiva** entre atributos não chave (violação da 3FN). A ignora a violação de 2FN; "
            "C erra o conceito de BCNF; D violaria até a 1FN."
        ),
    },
    {
        "id": "q-ti-041",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "SQL: LEFT JOIN, COUNT(*) vs COUNT(col), GROUP BY e HAVING",
        "difficulty": "Média",
        "style_tag": "Código SQL",
        "stem": r"""Considere as tabelas e dados em um banco SQL relacional:

- Tabela `departamentos(id, nome)`: `(1, 'TI')`, `(2, 'RH')`, `(3, 'Ensino')`
- Tabela `servidores(id, nome, dept_id)`: `(10, 'Ana', 1)`, `(11, 'Bruno', 1)`, `(12, 'Carla', 2)`

Analise a consulta SQL abaixo:

```sql
SELECT d.nome, COUNT(s.id) AS qtd
FROM departamentos d
LEFT JOIN servidores s ON s.dept_id = d.id
GROUP BY d.id, d.nome
ORDER BY d.id;
```

Qual será o resultado exato retornado pela consulta?""",
        "options": {
            "A": "`('TI', 2)`, `('RH', 1)` — o departamento `'Ensino'` é omitido por não possuir servidores.",
            "B": "`('TI', 2)`, `('RH', 1)`, `('Ensino', 1)` — pois `COUNT(s.id)` conta a linha gerada pelo `LEFT JOIN` mesmo quando `s.id` é `NULL`.",
            "C": "`('TI', 2)`, `('RH', 1)`, `('Ensino', 0)` — pois o `LEFT JOIN` preserva `'Ensino'` com `s.id = NULL` e `COUNT(s.id)` ignora valores `NULL`.",
            "D": "Erro de execução, pois não é permitido usar `COUNT()` junto com `LEFT JOIN`.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. O `LEFT JOIN` preserva todas as linhas de `departamentos`, gerando `(3, 'Ensino', NULL)` "
            "para o departamento sem servidores (eliminando A). A função `COUNT(coluna)` conta apenas valores "
            "**não nulos**, retornando **`0`** para `'Ensino'` (enquanto `COUNT(*)` contaria a linha e retornaria "
            "`1`, o que torna B uma pegadinha clássica!). D é falsa."
        ),
    },
    {
        "id": "q-ti-042",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "SQL: Ordem lógica de execução, WHERE vs HAVING e NULL",
        "difficulty": "Média",
        "style_tag": "Código SQL",
        "stem": r"""Um desenvolvedor escreveu a seguinte consulta para listar cursos cuja média de notas dos alunos aprovados seja maior ou igual a `7.0`:

```sql
SELECT curso_id, AVG(nota) AS media
FROM avaliacoes
WHERE nota >= 6.0 AND AVG(nota) >= 7.0
GROUP BY curso_id;
```

Sobre essa consulta SQL padrão, assinale a alternativa CORRETA.""",
        "options": {
            "A": "A consulta é inválida: funções de agregação como `AVG(nota)` não podem aparecer na cláusula `WHERE` (que filtra linhas antes do agrupamento), devendo ser movidas para a cláusula `HAVING`.",
            "B": "A consulta é válida porque, na ordem lógica de execução SQL, o `GROUP BY` é avaliado antes do `WHERE`.",
            "C": "A consulta só funcionará se o `AVG(nota) >= 7.0` for movido para o `ORDER BY`, substituindo o `GROUP BY`.",
            "D": "Para ignorar linhas sem nota, deve-se adicionar `AND nota != NULL` na cláusula `WHERE`.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Na ordem lógica de execução SQL (`FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> "
            "ORDER BY`), o `WHERE` executa **antes** do `GROUP BY`, filtrando linhas individuais; filtros sobre "
            "agregações (`AVG`, `COUNT`, `SUM`) exigem a cláusula **`HAVING`** (`HAVING AVG(nota) >= 7.0`). "
            "B inverte a ordem lógica; C erra o papel de `ORDER BY`; D cai na pegadinha do `NULL` (o correto é "
            "`IS NOT NULL`, pois `nota != NULL` sempre resulta em `UNKNOWN`)."
        ),
    },
    {
        "id": "q-ti-043",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "Subconjuntos da linguagem SQL (DDL, DML, DCL, TCL)",
        "difficulty": "Fácil",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""A respeito da classificação clássica dos comandos SQL, analise as assertivas:

I. `CREATE`, `ALTER`, `DROP` e `TRUNCATE` pertencem à **DDL** (*Data Definition Language*).
II. `GRANT` e `REVOKE` pertencem à **DCL** (*Data Control Language*), controlando privilégios de acesso no SGBD.
III. `COMMIT`, `ROLLBACK` e `SAVEPOINT` pertencem à **TCL** (*Transaction Control Language*).

Quais estão corretas?""",
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Todas as três assertivas estão corretas! DDL atua sobre a estrutura/definição (`CREATE`, `ALTER`, "
            "`DROP`, `TRUNCATE`); DML atua na manipulação de registros (`INSERT`, `UPDATE`, `DELETE`, além de "
            "`SELECT`/DQL); DCL gerencia permissões (`GRANT`, `REVOKE`); TCL controla transações (`COMMIT`, "
            "`ROLLBACK`, `SAVEPOINT`)."
        ),
    },
    {
        "id": "q-ti-044",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "Índices B-Tree vs Hash e EXPLAIN",
        "difficulty": "Difícil",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Em um banco PostgreSQL, uma tabela `eventos(id, campus_id, data_evento, descricao)` possui milhões de linhas e um índice **B-Tree composto** criado sobre `(campus_id, data_evento)`.

Considerando o funcionamento de índices B-Tree, Hash e planos de execução (`EXPLAIN`), assinale a alternativa CORRETA.""",
        "options": {
            "A": "Índices do tipo **Hash** são superiores aos índices **B-Tree** para consultas com operadores de intervalo (`BETWEEN`, `>=`) e ordenação (`ORDER BY`).",
            "B": "Pela regra do prefixo à esquerda, o índice B-Tree `(campus_id, data_evento)` pode atender consultas filtrando por `campus_id` isoladamente ou por `(campus_id, data_evento)`, incluindo intervalos em `data_evento`.",
            "C": "O comando `EXPLAIN ANALYZE DELETE FROM eventos WHERE id = 10;` apenas estima o plano de execução sem executar nem modificar qualquer linha na tabela.",
            "D": "Um índice B-Tree padrão em `descricao` acelera diretamente consultas com padrão `WHERE descricao LIKE '%edital%'` sem necessidade de índice especializado (como trigram/GIN).",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Índices B-Tree mantêm chaves ordenadas e obedecem à regra do prefixo à esquerda: "
            "`(campus_id, data_evento)` atende filtros em `campus_id` e `(campus_id, data_evento)` (incluindo "
            "faixas/intervalos e `ORDER BY`). A está errada: índices **Hash** suportam **apenas igualdade (`=`)**. "
            "C está errada: `EXPLAIN` puro não executa a query, mas **`EXPLAIN ANALYZE` executa realmente** o "
            "comando (no caso de `DELETE`/`UPDATE`, deve ser envolvido em `BEGIN ... ROLLBACK`). D está errada: "
            "B-Tree só acelera `LIKE 'prefixo%'`, não `LIKE '%meio%'`."
        ),
    },
    {
        "id": "q-ti-045",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "Transações ACID e Níveis de Isolamento",
        "difficulty": "Difícil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Durante uma auditoria de concorrência em um sistema financeiro, constatou-se que a Transação T1 executou duas vezes a mesma consulta `SELECT COUNT(*) FROM lancamentos WHERE valor > 1000;` dentro de uma única transação e obteve `12` na primeira leitura e `13` na segunda, porque a Transação T2 **inseriu e confirmou (`COMMIT`)** um novo lançamento de `R$ 1.500,00` nesse intervalo.

Qual fenômeno de concorrência ocorreu e qual nível de isolamento do padrão **ANSI SQL** garante a prevenção de **todos** os fenômenos (incluindo este)?""",
        "options": {
            "A": "Leitura Suja (*Dirty Read*) e nível `Read Committed`.",
            "B": "Leitura Fantasma (*Phantom Read*) e nível `Serializable`.",
            "C": "Leitura Não Repetível (*Non-Repeatable Read*) e nível `Read Uncommitted`.",
            "D": "Violação de Durabilidade e nível `Read Committed`.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Quando uma nova linha inserida e confirmada por outra transação aparece (ou uma linha "
            "desaparece por `DELETE`) ao reexecutar uma consulta por predicado/faixa dentro da mesma transação, "
            "ocorre **Leitura Fantasma (*Phantom Read*)**. No padrão **ANSI SQL**, apenas o nível mais estrito "
            "— **`Serializable`** — garante proteção contra Dirty Read, Non-Repeatable Read e Phantom Read. "
            "Dirty Read (A) envolveria dado **não confirmado**; Non-Repeatable Read refere-se à alteração (`UPDATE`) "
            "de uma mesma linha já lida."
        ),
    },
    {
        "id": "q-ti-046",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "Django ORM: Problema N+1, select_related e prefetch_related",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""No Django ORM, o modelo `Matricula` possui um campo `aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)` e um campo `tags = models.ManyToManyField(Tag)`. Uma view lista 200 matrículas acessando `m.aluno.nome` e `m.tags.all()`, gerando centenas de consultas SQL extras (Problema **N+1**).

Qual consulta corrige adequadamente o Problema N+1 para ambos os relacionamentos?""",
        "options": {
            "A": "`Matricula.objects.select_related('aluno').prefetch_related('tags')`",
            "B": "`Matricula.objects.prefetch_related('aluno').select_related('tags')`",
            "C": "`Matricula.objects.select_related('aluno', 'tags')`",
            "D": "`Matricula.objects.all().distinct()`",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. No Django ORM, **`select_related`** realiza um SQL **`JOIN`** e é usado para "
            "relacionamentos *single-valued* (`ForeignKey` e `OneToOneField`, como `'aluno'`). Já "
            "**`prefetch_related`** executa uma consulta separada com `IN (...)` e realiza o relacionamento em "
            "Python, sendo a ferramenta correta para *multi-valued* (`ManyToManyField`, como `'tags'`, e "
            "relacionamentos reversos). B e C falham porque `select_related` não suporta `ManyToManyField`; "
            "D não resolve o N+1."
        ),
    },
    {
        "id": "q-ti-047",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "SQLAlchemy 2.0, ORM e migrações",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Sobre o uso de ORMs em Python (SQLAlchemy 2.0 e Django ORM), analise as assertivas:

I. QuerySets do Django ORM são preguiçosos (*lazy*): encadear `.filter()` e `.exclude()` não dispara consulta ao banco até que o conjunto seja efetivamente avaliado (por iteração, `list()`, `count()`, etc.).
II. No SQLAlchemy 2.0, a mitigação do Problema N+1 pode ser feita com estratégias de *eager loading* como `joinedload()` (via SQL JOIN) e `selectinload()` (via segunda query `IN`).
III. O **Alembic** é a ferramenta oficial do ecossistema SQLAlchemy para versionamento e migração de esquemas de banco de dados.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I e II.",
            "B": "Apenas I e III.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Todas as três assertivas estão corretas! I descreve o comportamento preguiçoso (*lazy*) dos "
            "QuerySets do Django; II descreve corretamente `joinedload` e `selectinload` do SQLAlchemy 2.0; "
            "III identifica corretamente o Alembic como ferramenta padrão de migrações para SQLAlchemy."
        ),
    },
    {
        "id": "q-ti-048",
        "discipline": "ti",
        "module_id": "ti-05",
        "topic": "Bancos NoSQL e Teorema CAP",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""A respeito dos quatro grandes modelos de bancos NoSQL e do **Teorema CAP** (Eric Brewer), assinale a alternativa CORRETA.""",
        "options": {
            "A": "Redis (Chave-Valor), MongoDB (Documentos), Apache Cassandra (Família de Colunas) e Neo4j (Grafos) representam corretamente os quatro principais modelos NoSQL.",
            "B": "O Teorema CAP afirma que um banco distribuído sujeito a particionamento de rede pode garantir simultaneamente Consistência forte (C), Disponibilidade total (A) e Tolerância a Particionamento (P).",
            "C": "Bancos orientados a grafos como o Neo4j armazenam exclusivamente pares opacos chave-valor em memória RAM, sendo inadequados para consultas de múltiplos saltos em relacionamentos.",
            "D": "A Consistência (C) no Teorema CAP possui exatamente o mesmo significado da Consistência (C) em ACID, referindo-se apenas a restrições de chaves estrangeiras.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. A associação dos quatro modelos NoSQL e seus principais expoentes está exata. B erra "
            "o enunciado do Teorema CAP: sob partição de rede (P), deve-se escolher entre **CP** (consistência) "
            "ou **AP** (disponibilidade). C confunde Neo4j (grafos, especialista em travessia de relacionamentos) "
            "com Redis (chave-valor). D erra a distinção clássica: no CAP, C é consistência entre réplicas "
            "(linearizabilidade); em ACID, C é preservação das invariantes/regras do banco."
        ),
    },

    # =========================================================================
    # MÓDULO TI-06 — ENG. SOFTWARE, UML, TESTES, GIT E ÁGIL (q-ti-049 a q-ti-057)
    # =========================================================================
    {
        "id": "q-ti-049",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "Engenharia de Requisitos (RF vs RNF) e Verificação vs Validação",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""No levantamento de requisitos de um novo portal de inscrições do IFFar, foram registradas duas especificações:
- **Item 1**: *"O sistema deve permitir ao candidato emitir o boleto de inscrição em formato PDF."*
- **Item 2**: *"O sistema deve suportar 5.000 acessos simultâneos com tempo médio de resposta inferior a 300 ms e comunicação obrigatória via TLS 1.3."*

Classificando corretamente os itens na Engenharia de Requisitos, tem-se que:""",
        "options": {
            "A": "Ambos são Requisitos Funcionais, pois especificam comportamentos desejados do portal.",
            "B": "Item 1 é Requisito Não Funcional de usabilidade e Item 2 é Requisito Funcional de segurança.",
            "C": "Item 1 é Requisito Funcional (descreve o que o sistema faz) e Item 2 reúne Requisitos Não Funcionais (desempenho/escalabilidade e segurança).",
            "D": "Ambos são Requisitos Não Funcionais, pois mencionam formatos técnicos (PDF e TLS).",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. **Requisitos Funcionais** definem serviços e funcionalidades que o sistema deve prover "
            "(emitir boleto em PDF). **Requisitos Não Funcionais** estabelecem atributos de qualidade e restrições "
            "operacionais (concorrência, latência < 300 ms, criptografia TLS 1.3). A, B e D classificam incorretamente "
            "os requisitos."
        ),
    },
    {
        "id": "q-ti-050",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "UML 2.x: Diagrama de Casos de Uso (include vs extend)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Em um **Diagrama de Casos de Uso (UML 2.x)** do sistema de biblioteca do IFFar:
- Toda vez que o caso de uso **`Realizar Empréstimo`** é executado, o caso de uso **`Verificar Situação do Usuário`** deve ser obrigatoriamente executado.
- Opcionalmente, caso o usuário possua multas pendentes, o caso de uso **`Emitir Guia de Multa`** pode estender o comportamento de **`Realizar Empréstimo`**.

Assinale a alternativa que representa CORRETAMENTE os estereótipos e o **sentido das setas tracejadas** na UML 2.x.""",
        "options": {
            "A": "`Realizar Empréstimo --<<include>>--> Verificar Situação do Usuário` e `Emitir Guia de Multa --<<extend>>--> Realizar Empréstimo`.",
            "B": "`Verificar Situação do Usuário --<<include>>--> Realizar Empréstimo` e `Realizar Empréstimo --<<extend>>--> Emitir Guia de Multa`.",
            "C": "`Realizar Empréstimo --<<include>>--> Verificar Situação do Usuário` e `Realizar Empréstimo --<<extend>>--> Emitir Guia de Multa`.",
            "D": "`Realizar Empréstimo --<<extend>>--> Verificar Situação do Usuário` e `Emitir Guia de Multa --<<include>>--> Realizar Empréstimo`.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Na UML 2.x, **`<<include>>`** indica comportamento **obrigatório** e a seta parte do "
            "caso de uso **base** para o **incluído** (`Realizar Empréstimo -> Verificar Situação`). Já "
            "**`<<extend>>`** indica comportamento **opcional/condicional** e a seta parte do caso de uso "
            "**estensor PARA o caso de uso base** (`Emitir Guia de Multa -> Realizar Empréstimo`). B, C e D "
            "invertem a seta ou trocam os estereótipos."
        ),
    },
    {
        "id": "q-ti-051",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "UML 2.x: Diagrama de Classes e taxonomia de diagramas",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Sobre os diagramas da **UML 2.x**, analise as assertivas a seguir:

I. No Diagrama de Classes, a **Composição** é representada por um losango **preenchido (preto)** junto à classe *todo*, indicando forte dependência de ciclo de vida entre o todo e suas partes; já a **Agregação** usa um losango **vazio (branco)**, permitindo que a parte exista independentemente do todo.
II. O Diagrama de Sequência e o Diagrama de Atividades são classificados como diagramas **comportamentais**, enquanto o Diagrama de Componentes e o Diagrama de Implantação (*Deployment*) são diagramas **estruturais**.
III. O Diagrama de Implantação modela exclusivamente o fluxo de estados internos de uma única classe durante seu ciclo de vida.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "B",
        "explanation": (
            "I está correta: Composição = losango preto no todo (ciclo de vida dependente); Agregação = losango "
            "vazio no todo (parte sobrevive). II está correta: Sequência e Atividades são comportamentais; "
            "Componentes e Implantação são estruturais. III está **incorreta**: modelar o ciclo de vida de "
            "estados e transições de um objeto é papel do **Diagrama de Máquina de Estados**; o Diagrama de "
            "Implantação modela nós físicos/execução (servidores, contêineres) e os artefatos neles implantados."
        ),
    },
    {
        "id": "q-ti-052",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "Testes em Python com pytest, parametrize e fixtures",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Observe o arquivo de testes escrito com `pytest`:

```python
import pytest

def descontar(preco: float, percentual: float) -> float:
    if not (0 <= percentual <= 100):
        raise ValueError("Percentual inválido")
    return preco * (1 - percentual / 100)

@pytest.mark.parametrize("preco,perc,esperado", [
    (100.0, 10.0, 90.0),
    (200.0, 25.0, 150.0),
    (50.0, 0.0, 50.0),
])
def test_descontar_valido(preco, perc, esperado):
    assert descontar(preco, perc) == pytest.approx(esperado)

def test_descontar_invalido():
    with pytest.raises(ValueError, match="inválido"):
        descontar(100.0, 120.0)
```

Quantos **casos de teste individuais** o `pytest` coletará e executará nesse arquivo, e qual será o resultado?""",
        "options": {
            "A": "2 casos de teste; ambos passam.",
            "B": "4 casos de teste; todos os 4 passam.",
            "C": "4 casos de teste; `test_descontar_invalido` falha porque `pytest.raises` não aceita o argumento `match`.",
            "D": "3 casos de teste; `test_descontar_valido` falha porque `pytest` exige herdar de `unittest.TestCase`.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. O decorador `@pytest.mark.parametrize` expande `test_descontar_valido` em **3 casos de "
            "teste independentes** (um por tupla da lista), somados a `test_descontar_invalido` = **4 casos de "
            "teste**, todos passando (inclusive `pytest.raises(ValueError, match='inválido')`, que valida o tipo "
            "da exceção e o padrão regex na mensagem). `pytest` não exige herdar de `unittest.TestCase`."
        ),
    },
    {
        "id": "q-ti-053",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "TDD, técnicas de teste e unittest.mock.patch",
        "difficulty": "Difícil",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""O módulo `pagamentos.py` importa diretamente uma função com `from gateway import cobrar_cartao`. Durante a escrita de testes unitários com `unittest.mock.patch` dentro de uma prática de **TDD** (*Test-Driven Development*), assinale a alternativa CORRETA.""",
        "options": {
            "A": "No ciclo TDD, escreve-se primeiro toda a implementação produtiva completa (Green), depois os testes de aceitação (Red) e, por fim, removem-se os testes redundantes.",
            "B": "O teste de **caixa-branca** avalia o software exclusivamente por suas entradas e saídas conforme a especificação, sem acesso ao código-fonte interno.",
            "C": "Ao utilizar `@patch('gateway.cobrar_cartao')`, o mock intercepta automaticamente a referência local `cobrar_cartao` já vinculada no namespace de `pagamentos.py`.",
            "D": "O alvo correto do mock deve ser onde o nome é **procurado/utilizado** (`@patch('pagamentos.cobrar_cartao')`), e o ciclo TDD segue a sequência **Red (teste falhando) → Green (código mínimo para passar) → Refactor (melhoria mantendo testes verdes)**.",
        },
        "answer": "D",
        "explanation": (
            "Correta: D. Em Python, `from gateway import cobrar_cartao` cria uma referência local dentro de "
            "`pagamentos`; por isso, a regra oficial do `unittest.mock.patch` é fazer o patch **onde o objeto é "
            "usado** (`pagamentos.cobrar_cartao`), invalidando C. Além disso, TDD segue estritamente **Red → "
            "Green → Refactor** (invalidando A). B inverte o conceito: teste baseado apenas em especificação sem "
            "ver o código é **caixa-preta**."
        ),
    },
    {
        "id": "q-ti-054",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "Git: reset (--soft/--mixed/--hard) vs revert",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Um desenvolvedor percebeu que um commit `c4f9a12` já enviado (`git push`) há dois dias para a branch compartilhada `main` introduziu um bug em produção, e outros três colegas já publicaram novos commits acima dele.

Qual comando Git é a prática recomendada para desfazer com segurança as alterações de `c4f9a12` na branch pública `main` sem reescrever o histórico compartilhado?""",
        "options": {
            "A": "`git reset --hard c4f9a12~1 && git push --force`",
            "B": "`git reset --soft c4f9a12`",
            "C": "`git stash drop c4f9a12`",
            "D": "`git revert c4f9a12`",
        },
        "answer": "D",
        "explanation": (
            "Correta: D. **`git revert <commit>`** cria um **novo commit** que aplica o inverso das alterações "
            "do commit problemático, preservando intacto o histórico já publicado na branch compartilhada. "
            "`git reset` (A e B) reescreve o histórico e exige `--force`, quebrando os repositórios dos demais "
            "integrantes (além de `--hard` descartar commits/arquivos). C é inválido pois `git stash` gerencia "
            "alterações temporárias locais não commitadas."
        ),
    },
    {
        "id": "q-ti-055",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "Git: merge, rebase, fetch, pull, cherry-pick e stash",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Analise as assertivas sobre comandos do sistema de controle de versão **Git**:

I. `git fetch` baixa novos commits e referências do repositório remoto para o repositório local sem mesclá-los automaticamente à branch de trabalho atual, diferentemente de `git pull`.
II. `git rebase` reaplica commits de uma branch sobre uma nova base, produzindo um histórico linear porém gerando **novos hashes de commit** (reescrita de histórico).
III. `git cherry-pick <hash>` permite copiar e aplicar um commit específico de outra branch diretamente na branch atual.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Todas as três assertivas estão corretas! I diferencia com precisão `git fetch` (apenas baixa "
            "referências remotas) de `git pull` (`fetch` + `merge`/`rebase`); II explica corretamente a "
            "linearização com reescrita de hashes do `git rebase`; III descreve o uso exato do `git cherry-pick`."
        ),
    },
    {
        "id": "q-ti-056",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "Scrum (Guia 2020): responsabilidades, artefatos e eventos",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""De acordo com o **Guia do Scrum (versão 2020)**, assinale a alternativa CORRETA sobre responsabilidades, artefatos, compromissos e eventos.""",
        "options": {
            "A": "A **Sprint Review** tem como foco inspecionar pessoas, relacionamentos e processos do time, enquanto a **Sprint Retrospective** demonstra o Incremento pronto aos stakeholders.",
            "B": "A **Daily Scrum** é um evento de 1 hora conduzido obrigatoriamente pelo Product Owner para cobrar status individual de cada desenvolvedor.",
            "C": "Os três artefatos do Scrum e seus respectivos compromissos são: **Product Backlog** (Meta do Produto), **Sprint Backlog** (Meta da Sprint) e **Incremento** (Definição de Pronto — DoD).",
            "D": "O **Scrum Master** é o único responsável por ordenar o Product Backlog e tem autoridade exclusiva para cancelar uma Sprint em andamento.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. No Guia do Scrum 2020, cada um dos três artefatos possui um compromisso oficial: "
            "Product Backlog → Meta do Produto; Sprint Backlog → Meta da Sprint; Incremento → Definição de Pronto. "
            "A inverte Review (inspeção do Incremento/produto) e Retrospective (melhoria do processo/time). "
            "B erra tudo: a Daily Scrum dura **15 minutos** e é um evento dos **Developers**. D atribui ao Scrum "
            "Master funções que pertencem exclusivamente ao **Product Owner**."
        ),
    },
    {
        "id": "q-ti-057",
        "discipline": "ti",
        "module_id": "ti-06",
        "topic": "Kanban: WIP, Lead Time, Cycle Time e Throughput",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Uma equipe de sustentação de TI do IFFar adota o método **Kanban**. Um chamado é registrado pelo usuário na fila de entrada no **dia 1**, o desenvolvedor puxa o cartão para a coluna *Em Desenvolvimento* no **dia 4** e a correção é concluída e entregue em produção no **dia 6**.

Considerando as métricas e princípios do Kanban, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O **Lead Time** foi de 2 dias e o **Cycle Time** foi de 5 dias.",
            "B": "O Kanban exige iterações fixas (*Sprints*) de duas semanas e proíbe entregas contínuas antes do fechamento da iteração.",
            "C": "O **Lead Time** (da solicitação até a entrega) foi de **5 dias**, o **Cycle Time** (do início do trabalho até a entrega) foi de **2 dias**, e limitar o **WIP** (*Work In Progress*) ajuda a expor gargalos e reduzir o tempo de atravessamento.",
            "D": "Aumentar indefinidamente o limite de **WIP** reduz o *Cycle Time* segundo a Lei de Little, pois permite que cada desenvolvedor trabalhe em dez tarefas paralelas simultaneamente.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. No Kanban, **Lead Time** mede o tempo total desde o pedido do cliente até a entrega "
            "(dia 6 − dia 1 = **5 dias**); **Cycle Time** mede o tempo efetivo em execução desde quando o item "
            "é puxado para trabalho até a entrega (dia 6 − dia 4 = **2 dias**). Limitar o WIP reduz trocas de "
            "contexto e torna gargalos visíveis. A inverte Lead Time e Cycle Time; B descreve Scrum (Kanban é "
            "fluxo contínuo sem sprints obrigatórias); D viola a Lei de Little (`Cycle Time = WIP / Throughput`: "
            "inflar o WIP eleva o Cycle Time)."
        ),
    },

    # =========================================================================
    # MÓDULO TI-07 — SEGURANÇA, OWASP TOP 10 E LGPD (q-ti-058 a q-ti-066)
    # =========================================================================
    {
        "id": "q-ti-058",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "AuthN vs AuthZ, RBAC e armazenamento seguro de senhas",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Sobre autenticação, autorização, RBAC e armazenamento seguro de senhas em aplicações Python, analise as assertivas:

I. No modelo **RBAC** (*Role-Based Access Control*), permissões são associadas a **papéis** (ex.: `coordenador`, `docente`, `discente`) e os usuários recebem papéis, facilitando a aplicação do princípio do menor privilégio.
II. Para armazenar senhas no banco de dados com segurança contra ataques de força bruta e *rainbow tables*, deve-se usar funções lentas de derivação com *salt* único por senha, como **Argon2id**, **bcrypt** ou **PBKDF2**.
III. Utilizar `hashlib.md5(senha.encode()).hexdigest()` ou `sha256` puro sem salt é suficiente e recomendado pela OWASP para persistência de senhas de usuários em produção.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas II e III.",
            "C": "Apenas I e II.",
            "D": "I, II e III.",
        },
        "answer": "C",
        "explanation": (
            "I está correta: definição exata de RBAC. II está correta: Argon2id (preferencial OWASP), bcrypt, "
            "scrypt e PBKDF2 aplicam custo computacional/memória e *salt* único por usuário. III está "
            "**incorreta**: MD5 e SHA-256 puros são hashes criptográficos rápidos projetados para velocidade "
            "(não para senhas), vulneráveis a cracking em GPU e *rainbow tables*."
        ),
    },
    {
        "id": "q-ti-059",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "JWT (RFC 7519): estrutura, assinatura e segurança",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Uma API REST em FastAPI emite tokens **JWT (JWS)** no formato `Header.Payload.Signature` assinados com `HS256` ou `RS256`. Sobre a segurança e o funcionamento de JWTs, assinale a alternativa CORRETA.""",
        "options": {
            "A": "Os dados presentes no *Payload* de um JWT padrão (JWS) são criptografados com AES-256, permitindo armazenar senhas e números de cartão de crédito com sigilo absoluto.",
            "B": "A assinatura (*Signature*) de um JWT garante **integridade e autenticidade** contra adulteração, mas o Header e o Payload são apenas codificados em **Base64URL** (legíveis por qualquer pessoa); por isso, não se deve inserir dados secretos no Payload e o servidor deve restringir explicitamente os algoritmos aceitos (evitando ataques como `alg: none`).",
            "C": "Não é necessário definir a claim `exp` (expiração) em JWTs, pois o token é automaticamente invalidado no servidor assim que o usuário fecha a aba do navegador.",
            "D": "No algoritmo `HS256`, o emissor assina com uma chave privada RSA e qualquer microsserviço valida usando apenas a chave pública correspondente.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. Um JWT padrão (JWS) usa **codificação Base64URL** no Header e no Payload — qualquer um "
            "pode decodificá-los sem chave (sigilo exigiria JWE). A assinatura garante integridade/autenticidade, "
            "e o servidor deve validar assinatura, `exp` e fixar o algoritmo esperado (bloqueando `alg: none` e "
            "confusão de algoritmo). A confunde codificação Base64URL com criptografia; C ignora que JWT é "
            "stateless (sem `exp`, ficaria válido indefinidamente); D descreve **`RS256`** (assimétrico), e não "
            "`HS256` (HMAC simétrico com segredo compartilhado)."
        ),
    },
    {
        "id": "q-ti-060",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "OAuth 2.0 + PKCE e OpenID Connect (OIDC)",
        "difficulty": "Difícil",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""O IFFar vai integrar seus sistemas institucionais a um provedor central de identidade (*Single Sign-On*), suportando tanto aplicações web tradicionais quanto SPAs e aplicativos móveis.

Considerando as especificações **OAuth 2.0** e **OpenID Connect (OIDC)**, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O OAuth 2.0 é um protocolo exclusivamente de autenticação de usuários que exige que a aplicação cliente colete e armazene a senha institucional do usuário.",
            "B": "Para SPAs e aplicativos móveis modernos, o fluxo mais seguro e recomendado pela especificação atual é o *Implicit Grant*, pois envia o *Access Token* diretamente no fragmento da URL.",
            "C": "Os quatro papéis do OAuth 2.0 são *Resource Owner*, *Client*, *Authorization Server* e *Resource Server*; para clientes públicos (e recomendado em geral), usa-se **Authorization Code + PKCE**, e o **OpenID Connect (OIDC)** adiciona a camada padronizada de autenticação com o **`ID Token`**.",
            "D": "No OAuth 2.0, o *Resource Server* é o navegador do usuário final responsável por emitir novos *Refresh Tokens* sem validar assinaturas.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. Os 4 papéis do OAuth 2.0 estão exatos, **Authorization Code + PKCE** (`code_verifier` / "
            "`code_challenge`) é o fluxo padrão seguro (protege contra interceptação do código de autorização) e "
            "o **OIDC** estende o OAuth 2.0 com autenticação padronizada via `ID Token` (JWT). A está errada "
            "(OAuth 2.0 é delegação de autorização e evita compartilhar a senha com o cliente); B está errada "
            "(o fluxo *Implicit* foi descontinuado por insegurança no OAuth 2.1); D confunde *Resource Server* "
            "(API que hospeda os recursos) com o *Authorization Server*."
        ),
    },
    {
        "id": "q-ti-061",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "OWASP A03: SQL Injection e Command Injection em Python",
        "difficulty": "Média",
        "style_tag": "Código Python",
        "stem": r"""Analise as duas funções Python a seguir, encontradas em uma revisão de segurança:

```python
import sqlite3
import subprocess

def buscar_por_cpf(conn: sqlite3.Connection, cpf: str):
    sql = f"SELECT id, nome FROM pessoas WHERE cpf = '{cpf}'"
    return conn.execute(sql).fetchall()

def testar_host(host: str) -> str:
    return subprocess.check_output(f"ping -c 1 {host}", shell=True, text=True)
```

Quais vulnerabilidades do **OWASP Top 10 (A03 — Injection)** estão presentes e como mitigá-las corretamente?""",
        "options": {
            "A": "Ambas são seguras em Python 3, pois f-strings escapam automaticamente aspas simples SQL e metacaracteres de shell.",
            "B": "Apenas `testar_host` é vulnerável; `sqlite3` bloqueia SQL Injection por padrão mesmo com interpolação de strings.",
            "C": "Para mitigar ambas, basta remover espaços em branco com `.strip()` antes de interpolar as f-strings.",
            "D": "`buscar_por_cpf` sofre de **SQL Injection** (mitigar com query parametrizada `conn.execute('SELECT id, nome FROM pessoas WHERE cpf = ?', (cpf,))`) e `testar_host` sofre de **OS Command Injection** (mitigar passando lista de argumentos e `shell=False` com validação estrita do host).",
        },
        "answer": "D",
        "explanation": (
            "Correta: D. Interpolar entrada do usuário via f-string em SQL permite injeções como `' OR '1'='1` "
            "(SQL Injection); a defesa definitiva é usar **queries parametrizadas** (`?` no `sqlite3`, `%s` no "
            "`psycopg`, ou ORM sem concatenação). Já `shell=True` com f-string permite injetar comandos como "
            "`8.8.8.8; cat /etc/passwd` (Command Injection); a defesa é passar lista de argumentos com "
            "`shell=False` e validar rigorosamente o `host`. A, B e C trazem falsas sensações de segurança."
        ),
    },
    {
        "id": "q-ti-062",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "OWASP A01 (Broken Access Control / IDOR) e A05 (Misconfiguration)",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Em um portal de notas, o aluno autenticado com `id=42` acessa `/api/boletins/42` e, ao alterar manualmente a URL para `/api/boletins/43`, consegue visualizar o boletim de outro colega porque o backend apenas checa se o usuário está logado, sem validar se o boletim pertence ao solicitante. Além disso, o servidor Django em produção foi publicado com `DEBUG = True`.

Essas duas falhas enquadram-se no **OWASP Top 10 (2021)**, respectivamente, em:""",
        "options": {
            "A": "A10 (SSRF) e A06 (Vulnerable Components).",
            "B": "A03 (Injection) e A08 (Software Integrity Failures).",
            "C": "A02 (Cryptographic Failures) e A09 (Logging Failures).",
            "D": "A01 (Broken Access Control — vulnerabilidade do tipo IDOR) e A05 (Security Misconfiguration).",
        },
        "answer": "D",
        "explanation": (
            "Correta: D. Permitir acesso a recursos de terceiros apenas trocando o identificador na URL sem "
            "verificar autorização de propriedade no servidor é o clássico **IDOR** (*Insecure Direct Object "
            "Reference*), principal exemplo de **A01: Broken Access Control**. Deixar `DEBUG = True` no Django "
            "em produção expõe stack traces, configurações e variáveis internas, sendo exemplo clássico de "
            "**A05: Security Misconfiguration**. A, B e C classificam incorretamente as categorias OWASP."
        ),
    },
    {
        "id": "q-ti-063",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "OWASP A08 (Desserialização pickle/YAML) e A10 (SSRF)",
        "difficulty": "Difícil",
        "style_tag": "Código Python",
        "stem": r"""Um desenvolvedor criou dois endpoints em uma API interna:
1. Um endpoint recebe um payload binário enviado por usuários externos e executa `pickle.loads(payload)` para reconstruir um dicionário de filtros.
2. Outro endpoint recebe um parâmetro `url_avatar` fornecido pelo usuário e faz `requests.get(url_avatar)` diretamente do servidor sem validar o destino.

Assinale a alternativa que identifica CORRETAMENTE os riscos de segurança (OWASP Top 10) e as respectivas correções.""",
        "options": {
            "A": "O módulo `pickle` é seguro porque apenas recria tipos primitivos como `dict` e `list`, nunca executando funções durante `pickle.loads()`.",
            "B": "O endpoint 2 é vulnerável a **CSRF**, sendo completamente resolvido adicionando o cabeçalho `X-Frame-Options: DENY`.",
            "C": "Ambos os problemas são resolvidos habilitando HTTPS (TLS 1.3) no Nginx, não exigindo alterações no código Python.",
            "D": "O endpoint 1 sofre de **Desserialização Insegura (A08)** com risco de Execução Remota de Código (RCE) via `pickle.loads()` — deve ser substituído por JSON (`json.loads`); o endpoint 2 sofre de **SSRF (A10)**, podendo atingir serviços internos ou metadados cloud (`169.254.169.254`) — deve aplicar allowlist rigorosa e bloqueio de faixas de IP privadas/link-local.",
        },
        "answer": "D",
        "explanation": (
            "Correta: D. A própria documentação oficial do Python alerta que **`pickle` NÃO é seguro** para dados "
            "não confiáveis: um payload malicioso usando `__reduce__` executa comandos arbitrários (RCE) durante "
            "`pickle.loads()` (OWASP **A08**). No endpoint 2, permitir que o atacante escolha a URL buscada pelo "
            "servidor caracteriza **SSRF — Server-Side Request Forgery (A10)**, usado para varrer a intranet e "
            "roubar credenciais de metadados cloud (`169.254.169.254`). A, B e C estão incorretas."
        ),
    },
    {
        "id": "q-ti-064",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "XSS vs CSRF e segurança de Cookies",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Sobre os ataques web **XSS** (*Cross-Site Scripting*) e **CSRF** (*Cross-Site Request Forgery*) e os atributos de segurança de cookies HTTP, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O atributo de cookie **`HttpOnly`** impede que o cookie seja enviado sobre conexões HTTP não criptografadas, enquanto **`Secure`** impede sua leitura via `document.cookie` em JavaScript.",
            "B": "Um ataque **CSRF** consiste na injeção de código JavaScript malicioso na página da vítima, sendo mitigado exclusivamente pelo auto-escaping de HTML.",
            "C": "Cookies de sessão protegidos com **`HttpOnly`** dificultam o roubo via JavaScript em ataques **XSS**, **`Secure`** restringe o envio a HTTPS, e **`SameSite=Lax`/`Strict`** somado a **tokens anti-CSRF** mitiga ataques **CSRF**.",
            "D": "Armazenar o JWT de autenticação em `localStorage` torna-o imune a qualquer ataque XSS, pois scripts injetados não têm acesso a `window.localStorage`.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. Os três atributos de cookie têm funções distintas e complementares: `HttpOnly` bloqueia "
            "acesso via JS (`document.cookie`, mitigando roubo em XSS); `Secure` restringe o tráfego a HTTPS; "
            "`SameSite` controla envio cross-site e, combinado a token anti-CSRF, protege contra CSRF. A inverte "
            "`HttpOnly` e `Secure`; B descreve XSS chamando de CSRF; D é falsa porque qualquer JS injetado via "
            "XSS lê livremente `localStorage`."
        ),
    },
    {
        "id": "q-ti-065",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "LGPD (Lei 13.709/2018): Agentes de tratamento e DPO",
        "difficulty": "Fácil",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""À luz da **Lei Geral de Proteção de Dados Pessoais (LGPD — Lei nº 13.709/2018)**, analise as assertivas sobre os atores envolvidos no tratamento de dados:

I. **Controlador** é a pessoa natural ou jurídica, de direito público ou privado, a quem competem as decisões referentes ao tratamento de dados pessoais.
II. **Operador** é a pessoa natural ou jurídica, de direito público ou privado, que realiza o tratamento de dados pessoais em nome do controlador.
III. **Encarregado (DPO)** atua como canal de comunicação entre o controlador, os titulares dos dados e a Autoridade Nacional de Proteção de Dados (ANPD).

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Todas as três assertivas reproduzem fielmente os incisos VI, VII e VIII do art. 5º da Lei nº "
            "13.709/2018 (LGPD): Controlador toma as decisões; Operador executa em nome do controlador; "
            "Encarregado (DPO) faz a ponte entre controlador, titulares e ANPD."
        ),
    },
    {
        "id": "q-ti-066",
        "discipline": "ti",
        "module_id": "ti-07",
        "topic": "LGPD aplicada ao desenvolvimento: dados sensíveis, anonimização e bases legais",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Ao projetar um banco de dados acadêmico no IFFar em conformidade com a **LGPD (Lei nº 13.709/2018)**, assinale a alternativa CORRETA.""",
        "options": {
            "A": "A coleta do consentimento expresso do titular é a única base legal válida na LGPD para que uma instituição pública federal trate dados pessoais de seus alunos.",
            "B": "Dados **pseudonimizados** (em que a associação ao titular pode ser revertida mediante informação adicional mantida separadamente) são excluídos da aplicação da LGPD da mesma forma que dados anonimizados irreversíveis.",
            "C": "Informações sobre origem racial/étnica, saúde ou dados biométricos são classificadas como **dados pessoais sensíveis** (exigindo proteção reforçada), e órgãos públicos podem tratar dados com base em cumprimento de obrigação legal ou execução de políticas públicas, respeitando princípios como necessidade/minimização e *Privacy by Design*.",
            "D": "Pelo princípio da segurança, a LGPD dispensa o controlador de comunicar à ANPD incidentes de vazamento de dados caso os dados tenham sido armazenados em servidores próprios (*on-premises*).",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. Conforme arts. 5º, II, 6º, 7º, 11 e 23 da LGPD, dados de origem racial/étnica, saúde e "
            "biometria são **dados pessoais sensíveis**; órgãos públicos possuem bases legais próprias além do "
            "consentimento (cumprimento de obrigação legal e execução de políticas públicas — invalidando A); "
            "e o sistema deve aplicar minimização e segurança desde a concepção. B erra ao equiparar "
            "pseudonimização (ainda sujeita à LGPD) à anonimização irreversível. D viola o art. 48 (incidente "
            "com risco ou dano relevante deve ser comunicado à ANPD e ao titular independentemente de ser nuvem "
            "ou on-premises)."
        ),
    },

    # =========================================================================
    # MÓDULO TI-08 — LINUX, SHELL, WSGI/ASGI, NGINX, DOCKER, CI/CD (q-ti-067 a q-ti-075)
    # =========================================================================
    {
        "id": "q-ti-067",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Linux: permissões chmod, diretórios e Sticky Bit",
        "difficulty": "Fácil",
        "style_tag": "Código Bash/Docker",
        "stem": r"""Um administrador Linux executou os comandos abaixo em um servidor de aplicação Python:

```bash
chmod 640 /opt/app/.env
chmod 750 /opt/app/scripts
```

Assinale a alternativa que interpreta CORRETAMENTE as permissões aplicadas.""",
        "options": {
            "A": "`.env` ficou com `rw-r-----` (dono lê e grava; grupo apenas lê; outros sem acesso) e `scripts` ficou com `rwxr-x---` (dono tem acesso total; grupo pode listar e entrar no diretório com `cd`; outros sem acesso).",
            "B": "`.env` ficou executável para o dono e `scripts` permite que qualquer usuário do sistema (`outros`) grave novos arquivos dentro dele.",
            "C": "Para que um usuário consiga entrar no diretório `scripts` via comando `cd`, basta a permissão de leitura (`4`), sendo a permissão de execução (`1`) desnecessária em diretórios.",
            "D": "O comando `chmod 640` altera automaticamente o usuário proprietário e o grupo do arquivo para `root:root`.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Em notação octal (`r=4, w=2, x=1`): `640` = `rw-` (6), `r--` (4), `---` (0); `750` = "
            "`rwx` (7), `r-x` (5), `---` (0). Em diretórios Linux, a permissão **`x` (1)** é indispensável para "
            "entrar (`cd`) e atravessar o diretório (invalidando C). B interpreta incorretamente os dígitos; "
            "D confunde `chmod` (permissões) com `chown` (proprietário/grupo)."
        ),
    },
    {
        "id": "q-ti-068",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Linux: processos, sinais, systemd e journalctl",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Sobre gerenciamento de processos, sinais e serviços com `systemd` no Linux, analise as assertivas:

I. O sinal padrão enviado pelo comando `kill <PID>` é o **`SIGTERM` (15)**, que solicita encerramento gracioso do processo, enquanto `kill -9 <PID>` envia **`SIGKILL` (9)**, forçando o término imediato pelo kernel sem possibilidade de captura pela aplicação.
II. Após alterar um arquivo unitário em `/etc/systemd/system/api.service`, deve-se executar `systemctl daemon-reload` para que o `systemd` releia a definição atualizada.
III. O comando `systemctl enable api.service` (sem a opção `--now`) configura o serviço para iniciar automaticamente no próximo boot e, obrigatoriamente, já o coloca em execução imediata.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas II e III.",
            "C": "Apenas I e II.",
            "D": "I, II e III.",
        },
        "answer": "C",
        "explanation": (
            "I está correta: `SIGTERM (15)` permite shutdown gracioso (fechar conexões/flush de buffers), "
            "enquanto `SIGKILL (9)` mata o processo imediatamente no kernel. II está correta: `systemctl "
            "daemon-reload` recarrega os unit files modificados. III está **incorreta**: `systemctl enable` "
            "sozinho apenas cria o symlink para inicialização no boot, **não inicia** o serviço na hora "
            "(para habilitar e iniciar juntos usa-se `systemctl enable --now`)."
        ),
    },
    {
        "id": "q-ti-069",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Shell Script (Bash): redirecionamentos, aspas e códigos de saída",
        "difficulty": "Difícil",
        "style_tag": "Código Bash/Docker",
        "stem": r"""Analise o script Bash abaixo:

```bash
#!/usr/bin/env bash
set -euo pipefail

APP="iffar"
echo '$APP' "$APP"
python3 script.py > exec.log 2>&1
```

Sobre o comportamento desse script em Linux, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O comando `echo '$APP' \"$APP\"` imprimirá `iffar iffar`, pois aspas simples e duplas expandem variáveis igualmente no Bash.",
            "B": "O redirecionamento `> exec.log 2>&1` envia apenas a saída de erro (`stderr`) para `exec.log`, mantendo `stdout` no terminal.",
            "C": "Em `set -euo pipefail`, a opção `-o pipefail` faz com que um pipeline `cmd1 | cmd2` ignore falhas em `cmd1` sempre que `cmd2` retornar zero.",
            "D": "O comando `echo '$APP' \"$APP\"` imprimirá literalmente `$APP iffar`; `> exec.log 2>&1` direciona tanto `stdout` (1) quanto `stderr` (2) para `exec.log`; e `set -euo pipefail` aborta o script em erros (`-e`), variáveis não definidas (`-u`) ou falhas em qualquer etapa de um pipe (`-o pipefail`).",
        },
        "answer": "D",
        "explanation": (
            "Correta: D. No Bash, aspas simples (`'$APP'`) preservam o texto literalmente sem expansão, enquanto "
            "aspas duplas (`\"$APP\"`) expandem a variável → saída `$APP iffar` (invalidando A). Em `> exec.log 2>&1`, "
            "primeiro `stdout (1)` é direcionado para `exec.log` e depois `stderr (2)` passa a apontar para o "
            "mesmo descritor de `1` (ambos vão para `exec.log`, invalidando B). E `-o pipefail` faz exatamente "
            "o oposto de C: propaga o código de falha caso qualquer comando do pipe falhe."
        ),
    },
    {
        "id": "q-ti-070",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Servidores Python: WSGI (Gunicorn) vs ASGI (Uvicorn)",
        "difficulty": "Média",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""Ao preparar o deploy em produção de uma API assíncrona desenvolvida em **FastAPI** com suporte a **WebSockets**, a equipe analisa o servidor de aplicação Python adequado. Assinale a alternativa CORRETA.""",
        "options": {
            "A": "Deve-se utilizar o comando `python manage.py runserver` ou o servidor de desenvolvimento interno do Flask em produção por serem otimizados para alta concorrência.",
            "B": "O padrão **WSGI** (PEP 3333) suporta nativamente WebSockets e corrotinas `async`/`await` sem necessidade de ASGI.",
            "C": "O FastAPI exige a interface **ASGI** (assíncrona), podendo ser servido por **Uvicorn** ou **Hypercorn** (ou gerenciado por múltiplos workers do **Gunicorn** utilizando `-k uvicorn.workers.UvicornWorker`).",
            "D": "Servidores ASGI como o Uvicorn só podem executar um único processo e são incompatíveis com proxy reverso Nginx.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. **ASGI** (*Asynchronous Server Gateway Interface*) é a evolução assíncrona do WSGI, "
            "suportando `async`/`await`, HTTP/2 e WebSockets — sendo o protocolo exigido pelo FastAPI/Starlette, "
            "executado via Uvicorn/Hypercorn (ou Gunicorn gerenciando `UvicornWorker`). A é grave anti-padrão "
            "de segurança e desempenho; B erra porque WSGI é síncrono e não suporta WebSockets nativamente; "
            "D é falsa (Uvicorn suporta `--workers` e trabalha perfeitamente atrás do Nginx)."
        ),
    },
    {
        "id": "q-ti-071",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Nginx como Proxy Reverso, TLS e Balanceamento de Carga",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Em uma arquitetura web de produção com **Nginx** posicionado à frente de duas instâncias de uma aplicação Python (portas `8001` e `8002`), considere o bloco abaixo:

```nginx
upstream app_pool {
    least_conn;
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
}
```

Sobre o papel do Nginx nessa configuração, assinale a alternativa CORRETA.""",
        "options": {
            "A": "O Nginx atua como **proxy direto (forward proxy)** protegendo o navegador do cliente contra sites externos.",
            "B": "A diretiva `least_conn` encaminha cada nova requisição ao servidor backend do `upstream` que possui o **menor número de conexões ativas**, e o Nginx pode centralizar terminação TLS/HTTPS, entrega de arquivos estáticos e repasse de cabeçalhos como `X-Forwarded-For` e `X-Forwarded-Proto`.",
            "C": "A diretiva `least_conn` garante que um mesmo endereço IP de cliente seja sempre direcionado ao mesmo servidor backend (afinidade de sessão por IP).",
            "D": "O Nginx substitui o interpretador Python, executando diretamente arquivos `.py` sem necessidade de Gunicorn ou Uvicorn.",
        },
        "answer": "B",
        "explanation": (
            "Correta: B. O Nginx opera aqui como **proxy reverso** e balanceador de carga: `least_conn` envia "
            "novas requisições ao backend com menos conexões ativas no momento, enquanto o Nginx gerencia TLS, "
            "estáticos, compressão e cabeçalhos `X-Forwarded-*`. A confunde proxy direto com proxy reverso; "
            "C descreve a diretiva **`ip_hash`** (e não `least_conn`); D é falsa (Nginx repassa ao servidor "
            "WSGI/ASGI via `proxy_pass`)."
        ),
    },
    {
        "id": "q-ti-072",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Dockerfile: RUN vs CMD vs ENTRYPOINT, cache e EXPOSE",
        "difficulty": "Média",
        "style_tag": "Código Bash/Docker",
        "stem": r"""Analise o `Dockerfile` abaixo para uma API Python:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
ENTRYPOINT ["uvicorn", "main:app"]
CMD ["--host", "0.0.0.0", "--port", "8000"]
```

Assinale a alternativa CORRETA sobre as instruções desse `Dockerfile`.""",
        "options": {
            "A": "Copiar `requirements.txt` e executar `RUN pip install` antes de `COPY . .` aproveita o **cache de camadas** do Docker; `RUN` executa no *build*, enquanto `ENTRYPOINT` + `CMD` definem o comando e argumentos padrão no *runtime* (permitindo sobrescrever apenas os argumentos do `CMD` no `docker run`).",
            "B": "A instrução `EXPOSE 8000` publica automaticamente a porta 8000 na interface externa do servidor host, dispensando a opção `-p 8000:8000` no `docker run`.",
            "C": "`RUN` e `CMD` têm o mesmo momento de execução: ambos rodam toda vez que o contêiner é iniciado via `docker start`.",
            "D": "Ao executar `docker run minha-api --port 9000`, o argumento `--port 9000` substitui o `ENTRYPOINT`, impedindo que o `uvicorn` seja invocado.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Copiar `requirements.txt` antes do código-fonte evita reinstalar dependências a cada "
            "alteração de código (cache de camadas). `RUN` gera camadas durante o **`docker build`**; quando "
            "`ENTRYPOINT` e `CMD` (em forma JSON/exec) são combinados, `CMD` fornece argumentos padrão que "
            "podem ser substituídos no `docker run` mantendo o executável do `ENTRYPOINT` (o que também invalida "
            "C e D). B está incorreta: `EXPOSE` é apenas metadado/documentação — publicar a porta exige `-p`."
        ),
    },
    {
        "id": "q-ti-073",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Docker vs VMs, Volumes e Docker Compose",
        "difficulty": "Média",
        "style_tag": "Afirmações I/II/III",
        "stem": r"""Sobre contêineres Docker, persistência de dados e `docker-compose`, analise as assertivas:

I. Diferentemente de Máquinas Virtuais (que executam um kernel de sistema operacional convidado completo por VM), contêineres Docker compartilham o **kernel do sistema operacional hospedeiro**, utilizando recursos do Linux como **namespaces** (isolamento) e **cgroups** (limitação de recursos).
II. Como a camada gravável de um contêiner é efêmera, bancos de dados como PostgreSQL em Docker devem persistir seus dados utilizando **volumes nomeados** (ou *bind mounts*) para não perdê-los ao recriar o contêiner.
III. O arquivo `docker-compose.yml` permite declarar e orquestrar múltiplos serviços interdependentes (ex.: API Python, PostgreSQL, Redis e Nginx) em uma rede isolada com resolução DNS interna pelo nome do serviço.

Quais estão corretas?""",
        "options": {
            "A": "Apenas I.",
            "B": "Apenas I e II.",
            "C": "Apenas II e III.",
            "D": "I, II e III.",
        },
        "answer": "D",
        "explanation": (
            "Todas as três assertivas estão rigorosamente corretas! I diferencia contêineres (kernel "
            "compartilhado + namespaces + cgroups) de VMs; II explica corretamente a efemeridade do contêiner "
            "e a necessidade de volumes; III descreve corretamente a orquestração multi-serviço e DNS interno "
            "do Docker Compose."
        ),
    },
    {
        "id": "q-ti-074",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "CI/CD e estratégias de implantação (Blue-Green, Canary, Rolling)",
        "difficulty": "Fácil",
        "style_tag": "Estilo FUNDATEC",
        "stem": r"""No contexto de práticas modernas de **CI/CD** e estratégias de implantação em produção, assinale a alternativa CORRETA.""",
        "options": {
            "A": "Na **Entrega Contínua (*Continuous Delivery*)**, toda alteração aprovada na pipeline vai automaticamente para produção sem intervenção humana, enquanto na **Implantação Contínua (*Continuous Deployment*)** exige-se aprovação manual.",
            "B": "Na estratégia **Canary Release**, 100% do tráfego de produção é virado de uma só vez para a nova versão, sem qualquer período de observação gradual.",
            "C": "Na estratégia **Blue-Green Deployment**, mantêm-se dois ambientes de produção idênticos (o atual *Blue* e o novo *Green*), virando o tráfego após validação e permitindo **rollback instantâneo** caso ocorram falhas; já a **Entrega Contínua** mantém o código pronto para produção mediante **aprovação manual** de release.",
            "D": "A **Integração Contínua (CI)** dispensa testes automatizados e análise estática, focando exclusivamente na edição manual de arquivos no servidor de produção via FTP.",
        },
        "answer": "C",
        "explanation": (
            "Correta: C. Blue-Green mantém dois ambientes completos e vira o roteador/balanceador para o Green "
            "com rollback imediato para o Blue; e Continuous Delivery deixa o artefato sempre pronto para "
            "produção com **aprovação manual** (enquanto Continuous Deployment publica automaticamente em "
            "produção — A inverte os dois conceitos!). B descreve o oposto de Canary (que expõe inicialmente "
            "apenas uma pequena fatia do tráfego). D contraria totalmente o conceito de CI."
        ),
    },
    {
        "id": "q-ti-075",
        "discipline": "ti",
        "module_id": "ti-08",
        "topic": "Observabilidade (Logs, Métricas, Traces) e Health Checks",
        "difficulty": "Média",
        "style_tag": "Conceitual Aplicada",
        "stem": r"""Uma arquitetura de microsserviços em Python adota **Observabilidade** completa e *health checks* em seus contêineres. Assinale a alternativa CORRETA sobre os pilares da observabilidade e sondas de saúde.""",
        "options": {
            "A": "Os três pilares clássicos da observabilidade são **Logs** (registros discretos de eventos, preferencialmente estruturados em JSON), **Métricas** (séries temporais numéricas como latência p95 e taxa de erros 5xx — ex.: Prometheus/Grafana) e **Traces** (rastreamento distribuído de uma requisição entre serviços — ex.: OpenTelemetry).",
            "B": "A **Readiness Probe** reinicia imediatamente o contêiner quando falha, enquanto a **Liveness Probe** apenas remove o contêiner temporariamente do balanceador de carga sem reiniciá-lo.",
            "C": "Em aplicações conteinerizadas segundo *The Twelve-Factor App*, logs devem ser gravados exclusivamente em arquivos locais dentro da camada efêmera do contêiner, evitando `stdout` e `stderr`.",
            "D": "O rastreamento distribuído (*Traces*) substitui integralmente logs e métricas, dispensando monitoramento de CPU, memória e códigos de erro HTTP.",
        },
        "answer": "A",
        "explanation": (
            "Correta: A. Os 3 pilares da observabilidade são Logs, Métricas e Traces, atuando de forma "
            "complementar (invalidando D). B inverte as sondas: **Liveness Probe** verifica se o processo está "
            "saudável/vivo (falha → reinicia o contêiner), enquanto **Readiness Probe** verifica se está pronto "
            "para atender tráfego (falha → retira temporariamente do balanceador). C viola o *Twelve-Factor App*: "
            "contêineres devem emitir logs estruturados em `stdout`/`stderr` para coleta externa."
        ),
    },
]


