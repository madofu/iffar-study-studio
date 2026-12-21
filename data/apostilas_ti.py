"""
Apostilas completas de Conhecimentos Específicos (TI / Desenvolvedor Python).
Concurso IFFar Edital nº 406/2026 — Banca FUNDATEC.
"""

from __future__ import annotations

APOSTILAS_TI = [
    # =========================================================================
    # MÓDULO TI-01 — PYTHON 3.10+
    # =========================================================================
    {
        "id": "ti-01",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 1,
        "title": "Python 3.10+: Sintaxe, PEP 8, Recursos Avançados e Ecossistema",
        "subtitle": "Tipos nativos, mutabilidade, match/case, funções, dicas de tipo (type hints), geradores, decoradores (decorators), async/await, exceções e empacotamento",
        "priority": "Alta",
        "estimated_minutes": 60,
        "edital_items": [
            "Linguagem Python 3.10+: sintaxe, tipos nativos, mutabilidade e PEP 8",
            "Estruturas de controle, match/case (casamento de padrões estrutural / Structural Pattern Matching), funções, *args/**kwargs e recursão",
            "Dicas de tipo (Type Hints), compreensões (comprehensions), iteradores, geradores (yield), decoradores (decorators) e gerenciadores de contexto (context managers / with)",
            "Programação assíncrona (async/await/asyncio), tratamento de exceções e manipulação de arquivos JSON/CSV",
            "Módulos, pacotes, ambientes virtuais (venv), pip e empacotamento moderno (pyproject.toml)",
        ],
        "sections": [
            {
                "id": "ti-01-s1",
                "heading": "1. Tipos Nativos, Mutabilidade, Igualdade e PEP 8",
                "body_md": r"""Python é uma linguagem de **tipagem dinâmica e forte**: o tipo pertence ao **objeto** em tempo de execução (não à variável, que é apenas uma referência/rótulo), e o interpretador não realiza coerções implícitas arriscadas como `"10" + 5` (que lança `TypeError`).

### Classificação dos Tipos Nativos quanto à Mutabilidade

| Tipo | Exemplo | Mutável? | Ordenado? | Hashable (gera hash / pode ser chave de `dict`)? |
| :--- | :--- | :---: | :---: | :---: |
| `int`, `float`, `bool`, `complex` | `42`, `3.14`, `True` | Não | — | Sim |
| `str`, `bytes` | `"IFFar"`, `b"abc"` | Não | Sim | Sim |
| `tuple` | `(1, "a")` | Não | Sim | Sim, **desde que todos os elementos sejam hashables** |
| `frozenset` | `frozenset({1, 2})` | Não | Não | Sim |
| `list` | `[1, 2, 3]` | **Sim** | Sim | Não |
| `dict` | `{"k": "v"}` | **Sim** | Sim (inserção, 3.7+) | Não |
| `set` | `{1, 2, 3}` | **Sim** | Não | Não |
| `bytearray` | `bytearray(b"ab")` | **Sim** | Sim | Não |

### Identidade (`is`) vs. Igualdade (`==`) e Cópias
- `==` compara **valor** (invoca `__eq__`).
- `is` compara **identidade na memória** (`id(a) == id(b)`). Use `is` / `is not` para objetos únicos (*singletons*) como `None`, `True` e `False`.
- Atribuição (`b = a`) **nunca copia** um objeto: apenas cria outra referência para o mesmo endereço.
- `copy.copy(x)` (ou `x[:]`, `list(x)`) faz **cópia rasa** (*shallow copy*): cria novo contêiner, mas mantém referências para os objetos internos.
- `copy.deepcopy(x)` realiza **cópia profunda** (*deep copy*), clonando recursivamente estruturas aninhadas.

```python
import copy

# Cópia rasa vs. profunda
matriz = [[1, 2], [3, 4]]
rasa = matriz.copy()
profunda = copy.deepcopy(matriz)

matriz[0].append(99)
print(rasa)      # [[1, 2, 99], [3, 4]] -> afetada!
print(profunda)  # [[1, 2], [3, 4]]     -> intacta!

# Atenção ao bool: em Python, bool é subclasse de int!
print(isinstance(True, int))  # True
print(True + True + False)    # 2
print({1: "um", True: "verdadeiro"})  # {1: 'verdadeiro'} (hash(1) == hash(True) e 1 == True)
```

### Convenções Essenciais da PEP 8 (Guia de Estilo Oficial)
- **Indentação**: **4 espaços** por nível (nunca misturar tabs e espaços).
- **Comprimento de linha**: máximo de **79 caracteres** para código (72 para comentários e textos de documentação/*docstrings*).
- **Nomenclatura**:
  - Variáveis, funções e módulos: `snake_case` (`calcular_media`, `taxa_juros`).
  - Classes e exceções: `CapWords` / `PascalCase` (`ContaBancaria`, `SaldoInsuficienteError`).
  - Constantes: `UPPER_SNAKE_CASE` (`MAX_TENTATIVAS = 5`).
  - Atributos/métodos "internos" (convenção): `_auxiliar`.
- **Importações (*Imports*)**: sempre no topo do arquivo, em linhas separadas (`import os`, `import sys`), agrupados em 3 blocos separados por linha em branco: (1) biblioteca padrão, (2) bibliotecas de terceiros, (3) módulos locais da aplicação.
- **Comparação com `None`**: sempre `if valor is None:` (nunca `== None`).""",
                "fundatec_trap": "A FUNDATEC adora cobrar que `tuple` é sempre válida como chave de dicionário — FALSO! Uma tupla contendo uma lista interna, como `([1, 2], 3)`, NÃO é hashable e lança `TypeError: unhashable type: 'list'`. Outra pegadinha clássica é usar `==` com `None` ou afirmar que Python tem tipagem fraca por ser dinâmica (errado: Python tem tipagem dinâmica e FORTE).",
            },
            {
                "id": "ti-01-s2",
                "heading": "2. Controle de Fluxo, match/case (3.10+), Funções, Recursão e Dicas de Tipo (Type Hints)",
                "body_md": r"""### Laços com Cláusula `else` e Operador de Atribuição em Expressão (*Walrus* `:=`)
Em Python, `for` e `while` aceitam um bloco `else`, que é executado **somente quando o laço termina normalmente, sem ser interrompido por `break`**. Já o operador *walrus* ("morsa", `:=`, PEP 572, Python 3.8+) permite atribuir e avaliar um valor dentro da mesma expressão.

### Casamento de Padrões Estrutural (*Structural Pattern Matching* — `match`/`case`, PEP 634, Python 3.10+)
Muito mais poderoso que um `switch/case` tradicional, o `match`/`case` faz **desempacotamento estrutural** de sequências, dicionários, objetos e aceita **guardas condicionais** (`if`). Não há queda automática para o caso seguinte (*fall-through*), portanto não é necessário usar `break`.

```python
def processar_comando(evento: dict[str, object]) -> str:
    match evento:
        case {"tipo": "login", "usuario": str(user), "tentativas": n} if n <= 3:
            return f"Acesso permitido para {user}"
        case {"tipo": "login", "tentativas": n} if n > 3:
            return "Conta bloqueada temporariamente"
        case {"tipo": "erro", "codigo": 401 | 403 as cod}:
            return f"Falha de autorização HTTP {cod}"
        case _:
            return "Evento desconhecido"
```

### Funções: Assinatura Completa, Escopo LEGB e Recursão
Python suporta parâmetros posicionais-apenas (antes de `/`), posicionais ou nomeados, `*args` (tupla de posicionais extras), nomeados-apenas (após `*`) e `**kwargs` (dicionário de nomeados extras):

```python
def montar_requisicao(
    endpoint: str,
    /,
    metodo: str = "GET",
    *args: str,
    timeout: int = 30,
    **headers: str,
) -> dict[str, object]:
    return {"endpoint": endpoint, "metodo": metodo, "args": args, "timeout": timeout, "headers": headers}
```

- **Regra LEGB de resolução de nomes**: **L**ocal → **E**nclosing (função envolvente) → **G**lobal (módulo) → **B**uilt-in (nativo da linguagem, como `len`, `print`). Para reatribuir variável global usa-se `global`; para variável de função envolvente usa-se `nonlocal`.
- **Recursão**: toda função recursiva exige **caso base** (condição de parada) e **passo recursivo** que convirja ao caso base. Python **não** implementa otimização de recursão em cauda (*tail call optimization*) e impõe limite padrão de pilha de ~1000 chamadas (`sys.getrecursionlimit()`), lançando `RecursionError` ao excedê-lo.

### Dicas de Tipo (*Type Hints*) Modernas (Python 3.10+)
Anotações de tipo (PEP 484, 585, 604) documentam contratos e permitem análise estática por ferramentas como `mypy`, `pyright` e frameworks como FastAPI/Pydantic, mas **não são verificadas automaticamente pelo interpretador em tempo de execução**.

```python
from typing import Callable, TypeVar

T = TypeVar("T")

# Python 3.9+ permite genéricos nativos (list[int], dict[str, float])
# Python 3.10+ permite operador de união '|' no lugar de Optional/Union
def buscar_primeiro(itens: list[T], predicado: Callable[[T], bool]) -> T | None:
    for item in itens:
        if predicado(item):
            return item
    return None
```""",
                "fundatec_trap": "A armadilha nº 1 em funções Python: **parâmetro padrão mutável** (`def add(x, lista=[]):`). O valor padrão é avaliado UMA ÚNICA VEZ na definição da função (`def`), sendo compartilhado entre todas as chamadas subsequentes! A forma correta é `def add(x, lista: list | None = None): lista = [] if lista is None else lista`. Além disso, lembre-se de que `for...else` executa o `else` quando NÃO há `break`, e NÃO quando a lista está vazia apenas.",
            },
            {
                "id": "ti-01-s3",
                "heading": "3. Compreensões (Comprehensions), Iteradores, Geradores (yield), Decoradores (Decorators) e Gerenciadores de Contexto (Context Managers)",
                "body_md": r"""### Compreensões (*Comprehensions*) vs. Expressões Geradoras
Compreensões (*comprehensions*) criam coleções em memória de forma concisa e mais rápida que laços `for` com `.append()`. Já as **expressões geradoras** (entre parênteses) produzem itens sob demanda — avaliação preguiçosa (*lazy evaluation*) — consumindo memória constante `O(1)`.

```python
quadrados_lista = [x ** 2 for x in range(10) if x % 2 == 0]        # list (avaliação imediata)
mapa_quadrados  = {x: x ** 2 for x in range(5)}                    # dict comprehension
unicos          = {c.lower() for c in "IFFar"}                     # set comprehension
gen_quadrados   = (x ** 2 for x in range(1_000_000))               # generator (preguiçoso)
```

### Protocolo Iterador e Geradores (`yield`)
- **Iterável** (*Iterable*): objeto que implementa `__iter__()` retornando um iterador (ex.: `list`, `str`, `dict`).
- **Iterador** (*Iterator*): objeto que implementa `__iter__()` (retornando `self`) e `__next__()` (retornando o próximo elemento ou lançando `StopIteration`). Todo iterador é iterável, mas nem todo iterável é iterador.
- **Gerador** (*Generator*): função que contém `yield`. Ao ser chamada, **não executa seu corpo imediatamente**; retorna um objeto gerador que pausa a execução a cada `yield`, preservando estado local, e retoma no próximo `next()`. `yield from iteravel` delega a produção a outro iterável/subgerador.

### Decoradores (*Decorators*) e `functools.wraps`
Um **decorador** (*decorator*) é uma função de ordem superior que recebe um objeto chamável, envolve seu comportamento e retorna um novo chamável. Usar `@functools.wraps(func)` preserva metadados originais (`__name__`, `__doc__`, assinatura).

```python
from functools import wraps
import time

def cronometrar(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        duracao = time.perf_counter() - inicio
        print(f"{func.__name__} levou {duracao:.4f}s")
        return resultado
    return wrapper

@cronometrar
def somar_ate(n: int) -> int:
    return sum(range(n))
```

### Gerenciadores de Contexto (*Context Managers* — `with`)
Gerenciadores de contexto garantem aquisição e liberação determinística de recursos (arquivos, conexões de banco, travas de concorrência/*locks*), **mesmo quando ocorre uma exceção** no bloco interno. Implementam `__enter__` e `__exit__(exc_type, exc_val, exc_tb)` (se `__exit__` retornar `True`, a exceção é suprimida).

```python
from contextlib import contextmanager

@contextmanager
def conexao_simulada(dsn: str):
    print(f"Abrindo {dsn}")
    try:
        yield {"dsn": dsn, "ativa": True}
    finally:
        print(f"Fechando {dsn}")  # sempre executado!
```""",
                "fundatec_trap": "Atenção à ordem de aplicação de múltiplos decoradores (*decorators*) empilhados: em `@dec_a` acima de `@dec_b` sobre `def f():`, a equivalência é `f = dec_a(dec_b(f))` — ou seja, `dec_b` envolve `f` primeiro (de baixo para cima na definição), mas na chamada `dec_a` executa a entrada primeiro (de fora para dentro). Outra pegadinha: um gerador só pode ser percorrido **uma única vez**; após esgotado, novas iterações não retornam elementos.",
            },
            {
                "id": "ti-01-s4",
                "heading": "4. Programação Assíncrona (async/await), Exceções e JSON/CSV",
                "body_md": r"""### Programação Assíncrona com `asyncio` e o GIL
Python (CPython) possui o **GIL** (*Global Interpreter Lock* — Trava Global do Interpretador), que permite apenas uma linha de execução (*thread*) executar *bytecode* Python por vez no mesmo processo. Entender quando usar cada modelo de concorrência é tópico favorito da FUNDATEC:

| Modelo | Biblioteca | Ideal para | Limitação pelo GIL? |
| :--- | :--- | :--- | :--- |
| **Asyncio** (`async`/`await`) | `asyncio` | Entrada/saída intensiva (*I/O-bound*) com milhares de conexões (APIs, HTTP, websockets) | Fluxo único (*single-thread*) cooperativo (não sofre contenção de threads) |
| **Multithreading** (Múltiplas threads) | `threading` | Entrada/saída (*I/O*) bloqueante com bibliotecas síncronas (arquivos, drivers antigos) | Sim para uso intenso de CPU (*CPU-bound*); GIL é liberado em chamadas de I/O |
| **Multiprocessing** (Múltiplos processos) | `multiprocessing` | **Uso intenso de CPU (*CPU-bound*)** (cálculo pesado, processamento de imagem, IA/ML) | **Não** (cada processo tem seu próprio interpretador e GIL) |

```python
import asyncio

async def consultar_servico(nome: str, atraso: float) -> str:
    await asyncio.sleep(atraso)  # cede o controle ao Event Loop (não bloqueia!)
    return f"{nome}: OK"

async def main() -> None:
    # Execução concorrente das duas corrotinas (~0.5s total, não 0.8s)
    resultados = await asyncio.gather(
        consultar_servico("Auth", 0.3),
        consultar_servico("Pagamentos", 0.5),
    )
    print(resultados)

# asyncio.run(main())
```

> **Regra de ouro**: chamar uma função `async def` sem `await` (ou sem agendá-la no laço de eventos/*event loop*) **não executa** seu corpo — apenas retorna um objeto corrotina (`coroutine`). Além disso, usar `time.sleep()` dentro de uma corrotina bloqueia todo o Laço de Eventos (*Event Loop*); use sempre `await asyncio.sleep()`.

### Tratamento de Exceções
Na hierarquia Python, `BaseException` é a raiz, tendo como filhas diretas `SystemExit`, `KeyboardInterrupt`, `GeneratorExit` e `Exception`. Por isso, **nunca use `except:` nu** nem capture `BaseException` genericamente, pois isso impede `Ctrl+C` (`KeyboardInterrupt`).

- `try`: bloco monitorado.
- `except TipoErro as e`: captura exceções específicas (do mais específico ao mais genérico).
- `else`: executa **somente se nenhuma exceção** ocorreu no `try`.
- `finally`: executa **sempre** (com ou sem exceção, e até mesmo após `return` dentro do `try`).
- `raise NovoErro("msg") from erro_original`: encadeamento explícito de exceções (*exception chaining*).

### Manipulação de Arquivos, JSON e CSV
```python
import csv
import json
from pathlib import Path

# JSON: dump/load (arquivo) vs dumps/loads (string)
dados = {"edital": "406/2026", "vagas": 1, "ativo": True}
texto_json = json.dumps(dados, ensure_ascii=False, indent=2)
recuperado = json.loads(texto_json)

# CSV com DictReader / DictWriter (sempre especificar encoding e newline="")
caminho = Path("candidatos.csv")
with caminho.open("w", encoding="utf-8", newline="") as f:
    escritor = csv.DictWriter(f, fieldnames=["nome", "nota"])
    escritor.writeheader()
    escritor.writerow({"nome": "Ana", "nota": 88.5})
```""",
                "fundatec_trap": "A banca costuma trocar `json.load`/`json.loads` e `json.dump`/`json.dumps`: o sufixo **`s`** significa **string** (`loads` lê de string, `dumps` gera string); sem o `s`, opera sobre objeto de arquivo (*file-like object*). Também é pegadinha afirmar que `finally` só roda quando há erro ou que `finally` não executa se houver `return` no `try` — o `finally` SEMPRE executa!",
            },
            {
                "id": "ti-01-s5",
                "heading": "5. Módulos, Pacotes, Ambientes Virtuais (venv), pip e Empacotamento (pyproject.toml)",
                "body_md": r"""### Módulos, Pacotes e Importação
- **Módulo**: qualquer arquivo `.py`.
- **Pacote regular**: diretório contendo `__init__.py` (que inicializa o pacote e pode definir `__all__`). Desde o Python 3.3 (PEP 420), também existem pacotes de espaço de nomes (*Namespace Packages*) sem `__init__.py`.
- **`if __name__ == "__main__":`**: quando um arquivo é executado diretamente (`python app.py`), `__name__` vale `"__main__"`; quando é importado por outro módulo, `__name__` vale o nome qualificado do módulo.
- **Ordem de busca de módulos (`sys.path`)**: (1) módulos nativos (*built-in*), (2) diretório do script atual (ou diretório de trabalho no modo interativo), (3) variável `PYTHONPATH`, (4) diretório `site-packages` do ambiente ativo.

### Ambientes Virtuais (`venv`) e `pip`
Ambientes virtuais isolam dependências por projeto, evitando conflitos de versão no Python do sistema operacional.

```bash
# Criar ambiente virtual usando módulo nativo da biblioteca padrão
python -m venv .venv

# Ativar no Linux/macOS e no Windows (PowerShell)
source .venv/bin/activate
# .\.venv\Scripts\Activate.ps1

# Instalar dependências e congelar versões exatas
pip install fastapi uvicorn pytest
pip freeze > requirements.txt
pip install -r requirements.txt
```

### Empacotamento Moderno com `pyproject.toml` (PEPs 517, 518 e 621)
O arquivo `pyproject.toml` substituiu o legado `setup.py` + `setup.cfg` como padrão oficial da comunidade Python para declarar o sistema de construção (*build*), metadados do projeto, dependências e configurações de ferramentas (`pytest`, `ruff`, `black`, `mypy`).

```toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "iffar-api"
version = "1.0.0"
requires-python = ">=3.10"
dependencies = [
    "fastapi>=0.115",
    "pydantic>=2.9",
]

[project.optional-dependencies]
dev = ["pytest>=8.0", "ruff>=0.6"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```""",
                "fundatec_trap": "Cuidado com questões que confundem `requirements.txt` com `pyproject.toml` ou afirmam que `venv` precisa ser instalado via `pip` — `venv` faz parte da **biblioteca padrão** do Python desde a versão 3.3 (diferente de `virtualenv`, que é pacote de terceiros). Também lembre-se de que `pip install -e .` instala o pacote em modo **editável** (*editable install*) para desenvolvimento local.",
            },
        ],
        "quick_review": [
            "Python tem tipagem dinâmica e FORTE; variáveis são referências a objetos; `is` testa identidade (`id`) e `==` testa igualdade de valor.",
            "Mutáveis (`list`, `dict`, `set`) não são hashables; tuplas só são hashables se todos os seus itens forem imutáveis/hashables.",
            "PEP 8: 4 espaços de indentação, 79 caracteres/linha, `snake_case` (funções/variáveis), `PascalCase` (classes), `UPPER_CASE` (constantes) e `is None`.",
            "Nunca use objeto mutável como valor padrão de parâmetro (`def f(a=[]):`) — ele é avaliado uma só vez na definição da função.",
            "`match`/`case` (Python 3.10+) faz casamento estrutural (*pattern matching*) com guardas `if` e sem queda entre casos (*fall-through*); `for...else` executa o `else` se não houve `break`.",
            "Geradores (`yield`) avaliam sob demanda (`O(1)` de memória) e são consumidos uma única vez; `@functools.wraps` preserva metadados em decoradores (*decorators*).",
            "GIL limita multithreading para uso intenso de CPU (*CPU-bound* — use `multiprocessing`), enquanto `asyncio` (`async`/`await`) brilha em concorrência de entrada/saída (*I/O-bound*) cooperativa.",
            "`json.loads`/`dumps` trabalham com strings (`s`); `venv` é nativo da biblioteca padrão (*stdlib*); `pyproject.toml` é o padrão moderno (PEPs 517/518/621).",
        ],
    },

    # =========================================================================
    # MÓDULO TI-02 — ESTRUTURAS DE DADOS, ALGORITMOS E BIG-O
    # =========================================================================
    {
        "id": "ti-02",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 2,
        "title": "Estruturas de Dados, Algoritmos e Complexidade Big-O",
        "subtitle": "Notação assintótica, estruturas nativas do Python, pilhas, filas/deque, árvores, busca e algoritmos de ordenação",
        "priority": "Alta",
        "estimated_minutes": 55,
        "edital_items": [
            "Análise assintótica de algoritmos: complexidade de tempo e espaço (Notação Big-O, Ômega e Theta)",
            "Estruturas de dados em Python: list, tuple, dict, set, pilhas, filas (collections.deque) e árvores",
            "Algoritmos de busca: busca linear e busca binária",
            "Algoritmos de ordenação: Bubble, Insertion, Selection, Merge, Quick e Timsort",
        ],
        "sections": [
            {
                "id": "ti-02-s1",
                "heading": "1. Análise Assintótica e Notação Big-O",
                "body_md": r"""A análise assintótica mede como o tempo de execução (ou uso de memória) de um algoritmo cresce conforme o tamanho da entrada `n` tende ao infinito, ignorando constantes multiplicativas e termos de menor ordem.

- **Big-O (`O(f(n))`)**: limite assintótico **superior** (garante que o crescimento não ultrapassa `c * f(n)` — muito usado para expressar o **pior caso**).
- **Big-Ômega (`Ω(f(n))`)**: limite assintótico **inferior** (crescimento mínimo, frequentemente associado ao melhor caso).
- **Big-Theta (`Θ(f(n))`)**: limite assintótico **justo** (quando os limites superior e inferior têm a mesma ordem de grandeza).

### Hierarquia das Ordens de Crescimento (da mais rápida à mais lenta)

| Notação | Nome | Exemplo Típico | Comportamento para `n = 1.000` |
| :--- | :--- | :--- | :--- |
| `O(1)` | Constante | Acesso por índice em `list`, busca em `dict`/`set` | ~1 operação |
| `O(log n)` | Logarítmica | Busca binária em vetor ordenado | ~10 operações |
| `O(n)` | Linear | Busca linear, `sum(lista)`, percorrer árvore | ~1.000 operações |
| `O(n log n)` | Linearítmica | Merge Sort, Timsort, Quick Sort (médio) | ~10.000 operações |
| `O(n²)` | Quadrática | Bubble, Insertion e Selection Sort (pior caso); 2 laços aninhados | ~1.000.000 operações |
| `O(2^n)` | Exponencial | Fibonacci recursivo sem memoização, subconjuntos | Intratável |
| `O(n!)` | Fatorial | Permutações, Caixeiro Viajante força bruta | Intratável |

### Regras Rápidas de Simplificação
1. **Descarte constantes**: `O(3n + 50)` simplifica para `O(n)`.
2. **Mantenha apenas o termo dominante**: `O(n² + 100n + log n)` simplifica para `O(n²)`.
3. **Passos sequenciais somam; laços aninhados sobre a mesma entrada multiplicam**.
4. **Entradas independentes preservam suas variáveis**: percorrer `A` (tamanho `n`) e dentro dele percorrer `B` (tamanho `m`) tem complexidade `O(n * m)`, **não** `O(n²)`.

```python
# Exemplo de complexidade O(n) vs O(n²) para detectar duplicados
def tem_duplicado_quadratico(nums: list[int]) -> bool:
    # O(n²) tempo, O(1) espaço
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False

def tem_duplicado_linear(nums: list[int]) -> bool:
    # O(n) tempo médio, O(n) espaço (trade-off tempo x espaço usando set)
    vistos: set[int] = set()
    for n in nums:
        if n in vistos:
            return True
        vistos.add(n)
    return False
```""",
                "fundatec_trap": "A FUNDATEC costuma afirmar que Big-O significa exclusivamente 'pior caso' — tecnicamente Big-O é um **limite superior assintótico** que pode ser aplicado tanto ao pior caso quanto ao caso médio ou melhor caso (ex.: 'no melhor caso, Insertion Sort é O(n)'). Outra pegadinha é reduzir dois loops aninhados sobre coleções distintas de tamanhos `n` e `m` para `O(n²)` em vez de `O(n * m)`.",
            },
            {
                "id": "ti-02-s2",
                "heading": "2. Estruturas Nativas do Python e Tabela Completa de Complexidade Big-O",
                "body_md": r"""Conhecer a implementação interna das coleções do CPython evita gargalos silenciosos e resolve diretamente questões de desempenho em prova:

- **`list`**: implementada como **vetor dinâmico contíguo de ponteiros** com pré-alocação de folga (*over-allocation*). Por isso, acesso por índice (`lst[i]`) e inserção/remoção no **final** (`append`, `pop()`) são `O(1)` (amortizado para `append`), mas inserir ou remover no **início** (`insert(0, x)`, `pop(0)`) exige deslocar todos os demais elementos: **`O(n)`**!
- **`dict` e `set`**: implementados como **tabelas hash** com endereçamento aberto (*open addressing*). Busca (`x in d`), inserção e remoção são **`O(1)` no caso médio** e **`O(n)` no pior caso** (colisões extremas de hash ou redimensionamento). Desde o Python 3.7, `dict` garante oficialmente a preservação da **ordem de inserção**.
- **`collections.deque`**: implementada como **lista duplamente encadeada de blocos fixos**. Inserir/remover nas **duas extremidades** (`append`, `appendleft`, `pop`, `popleft`) é **`O(1)`**, mas acesso arbitrário por índice no meio (`dq[i]`) é **`O(n)`**.

### Tabela Completa de Complexidade Big-O em Python (CPython)

| Estrutura | Operação | Caso Médio | Pior Caso | Observação |
| :--- | :--- | :---: | :---: | :--- |
| **`list`** | Acesso/alteração `a[i]` | `O(1)` | `O(1)` | Array contíguo |
| **`list`** | `append(x)` / `pop()` (final) | `O(1)`* | `O(n)` | *Amortizado `O(1)` |
| **`list`** | `insert(0, x)` / `pop(0)` / `remove(x)` | `O(n)` | `O(n)` | Desloca elementos |
| **`list`** | `x in lista` (busca) | `O(n)` | `O(n)` | Varredura linear |
| **`list`** | `lista[i:j]` (fatiamento de tamanho `k`) | `O(k)` | `O(k)` | Copia `k` referências |
| **`list`** | `sort()` / `sorted()` (Timsort) | `O(n log n)` | `O(n log n)` | Melhor caso `O(n)` |
| **`dict`** | `d[k]`, `d[k] = v`, `del d[k]`, `k in d` | `O(1)` | `O(n)` | Tabela hash |
| **`set`** | `x in s`, `s.add(x)`, `s.remove(x)` | `O(1)` | `O(n)` | Tabela hash |
| **`set`** | União `s \| t` / Interseção `s & t` | `O(len(s)+len(t))` | `O(len(s)*len(t))` | Interseção média `O(min(s,t))` |
| **`deque`** | `append`, `appendleft`, `pop`, `popleft` | `O(1)` | `O(1)` | Ideal para Fila (FIFO) |
| **`deque`** | Acesso por índice `dq[i]` (meio) | `O(n)` | `O(n)` | `O(1)` apenas nas pontas |""",
                "fundatec_trap": "A pegadinha mais recorrente em provas Python: usar `list.pop(0)` para implementar uma fila (FIFO) achando que é `O(1)` — é **`O(n)`**! Para filas eficientes em Python, o padrão oficial é `collections.deque` com `append()` e `popleft()` em `O(1)`. Outra armadilha: testar `x in lista` dentro de um laço `for` transforma um algoritmo que deveria ser `O(n)` em `O(n²)` — converta para `set` antes!",
            },
            {
                "id": "ti-02-s3",
                "heading": "3. Pilhas (Stack), Filas (Queue), Listas Encadeadas e Árvores",
                "body_md": r"""### Pilhas (*Stack* — LIFO) e Filas (*Queue* — FIFO)
- **Pilha (LIFO — *Last In, First Out*, "último a entrar, primeiro a sair")**: o último elemento inserido é o primeiro a sair. Usos: pilha de chamadas de funções (*call stack*), desfazer/refazer (Ctrl+Z), validação de parênteses balanceados, busca em profundidade (DFS). Em Python: `list` com `append()` e `pop()` em `O(1)`.
- **Fila (FIFO — *First In, First Out*, "primeiro a entrar, primeiro a sair")**: o primeiro elemento inserido é o primeiro a sair. Usos: filas de impressão/mensagens, escalonamento de tarefas, busca em largura (BFS). Em Python: `collections.deque` com `append()` e `popleft()` em `O(1)` (ou `queue.Queue` para ambiente seguro em múltiplas threads / *thread-safe*).
- **Fila de Prioridade (Heap)**: em Python, o módulo `heapq` implementa uma **árvore de prioridade mínima (*min-heap*)** binária sobre `list`, oferecendo `heappush` e `heappop` em `O(log n)` e consulta ao menor elemento (`heap[0]`) em `O(1)`.

```python
from collections import deque

# Pilha (LIFO) para validar parênteses balanceados - O(n)
def parenteses_validos(expr: str) -> bool:
    pares = {")": "(", "]": "[", "}": "{"}
    pilha: list[str] = []
    for ch in expr:
        if ch in "([{":
            pilha.append(ch)
        elif ch in pares:
            if not pilha or pilha.pop() != pares[ch]:
                return False
    return not pilha

# Fila (FIFO) eficiente com deque - O(1) por operação
fila = deque(["tarefa_1", "tarefa_2"])
fila.append("tarefa_3")       # entra no fim
proxima = fila.popleft()      # sai do início -> "tarefa_1"
```

### Árvores e Árvore Binária de Busca (BST)
Uma **árvore** é uma estrutura hierárquica acíclica composta por nós ligados por arestas, a partir de um nó **raiz**; nós sem filhos são **folhas**.
- **Árvore Binária**: cada nó possui no máximo 2 filhos (esquerdo e direito).
- **Árvore Binária de Busca (BST)**: para todo nó `x`, todas as chaves da subárvore **esquerda** são **menores** que `x` e todas as chaves da subárvore **direita** são **maiores** que `x`.
  - Busca, inserção e remoção: **`O(h)`**, onde `h` é a altura da árvore (`O(log n)` se balanceada, mas degenera para **`O(n)`** se inserida já ordenada, virando lista encadeada!).
  - **Árvores Balanceadas** (AVL, Rubro-Negra, B-Tree): mantêm `h = O(log n)` garantindo operações logarítmicas mesmo no pior caso.

### Percursos Clássicos em Árvores Binárias
1. **Pré-ordem (*Pre-order*)**: Raiz → Esquerda → Direita (útil para serializar/clonar árvore).
2. **Em-ordem (*In-order*)**: Esquerda → Raiz → Direita (**em uma BST, visita os elementos em ordem crescente!**).
3. **Pós-ordem (*Post-order*)**: Esquerda → Direita → Raiz (útil para liberar/excluir nós filhos antes do pai).
4. **Em largura (*Level-order* / BFS)**: nível por nível, usando uma **Fila (`deque`)**.""",
                "fundatec_trap": "Questão clássica de concurso: 'Qual percurso em uma Árvore Binária de Busca (BST) lista os elementos em ordem crescente?' Resposta: **Em-ordem (In-order)**! Além disso, não caia na pegadinha de dizer que toda BST tem busca `O(log n)` no pior caso: sem balanceamento (como AVL ou Rubro-Negra), o pior caso de uma BST é **`O(n)`**.",
            },
            {
                "id": "ti-02-s4",
                "heading": "4. Algoritmos de Busca e Ordenação (incluindo Timsort)",
                "body_md": r"""### Busca Linear vs. Busca Binária
- **Busca Linear**: percorre elemento a elemento. Funciona em qualquer coleção (ordenada ou não). Tempo: `O(n)`.
- **Busca Binária**: exige **coleção ordenada** com acesso aleatório (`O(1)`). A cada iteração, compara com o elemento do meio e descarta metade do espaço de busca. Tempo: **`O(log n)`**. Em Python, a biblioteca padrão oferece o módulo **`bisect`** (`bisect_left`, `bisect_right`).

```python
def busca_binaria(arr: list[int], alvo: int) -> int:
    esq, dir_ = 0, len(arr) - 1
    while esq <= dir_:
        meio = (esq + dir_) // 2
        if arr[meio] == alvo:
            return meio
        if arr[meio] < alvo:
            esq = meio + 1
        else:
            dir_ = meio - 1
    return -1
```

### Comparativo Completo dos Algoritmos de Ordenação

| Algoritmo | Melhor Caso | Caso Médio | Pior Caso | Espaço Extra | Estável? | Estratégia |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Bubble Sort** | `O(n)`* | `O(n²)` | `O(n²)` | `O(1)` | Sim | Trocas adjacentes (*com sinalizador/*flag* de parada) |
| **Insertion Sort** | `O(n)` | `O(n²)` | `O(n²)` | `O(1)` | Sim | Insere cada item na sublista ordenada |
| **Selection Sort** | `O(n²)` | `O(n²)` | `O(n²)` | `O(1)` | **Não** | Seleciona o mínimo a cada passagem |
| **Merge Sort** | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(n)` | Sim | Divisão e conquista + intercalação |
| **Quick Sort** | `O(n log n)` | `O(n log n)` | **`O(n²)`** | `O(log n)` | **Não** | Divisão e conquista por particionamento (pivô) |
| **Timsort (Python)** | **`O(n)`** | `O(n log n)` | `O(n log n)` | `O(n)` | **Sim** | Híbrido (**Merge Sort + Insertion Sort**) |

### Pontos-Chave sobre Ordenação em Python
- **Estabilidade**: um algoritmo é **estável** quando elementos com chaves iguais preservam sua ordem relativa original. Isso permite ordenações em múltiplas chaves encadeadas.
- **Quick Sort**: muito rápido na prática por boa localidade de cache, mas seu **pior caso é `O(n²)`** (ocorre quando o pivô escolhido é sempre o menor ou maior elemento, ex.: lista já ordenada escolhendo o primeiro elemento como pivô).
- **Timsort**: algoritmo nativo de `list.sort()` (altera no próprio lugar/*in-place*, retorna `None`) e `sorted()` (retorna nova lista). Identifica sequências já ordenadas (*runs*), ordena blocos pequenos com **Insertion Sort** e intercala com **Merge Sort**.

```python
# Estabilidade do Timsort e diferença entre sort() vs sorted()
alunos = [("Carlos", 8), ("Ana", 9), ("Bruno", 8)]
ordenados = sorted(alunos, key=lambda x: x[1], reverse=True)
# [('Ana', 9), ('Carlos', 8), ('Bruno', 8)] -> Carlos permanece antes de Bruno!
```""",
                "fundatec_trap": "Três pegadinhas clássicas da FUNDATEC sobre ordenação: (1) dizer que `list.sort()` retorna a lista ordenada — FALSO, retorna **`None`** (modifica a lista original no lugar / *in-place*), enquanto `sorted()` retorna uma nova lista; (2) dizer que Quick Sort tem pior caso `O(n log n)` — FALSO, seu pior caso é **`O(n²)`**; (3) dizer que Selection Sort é `O(n)` no melhor caso — FALSO, ele sempre varre o restante do vetor para achar o mínimo, sendo **`O(n²)` em todos os casos**.",
            },
        ],
        "quick_review": [
            "Big-O (`O`) = limite superior; Big-Ômega (`Ω`) = limite inferior; Big-Theta (`Θ`) = limite justo.",
            "Ordem de crescimento: `O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2^n) < O(n!)`.",
            "Em Python: `list.append()`/`pop()` no fim = `O(1)`; `list.insert(0)`/`pop(0)` = `O(n)`; use `collections.deque` para filas (`popleft()` = `O(1)`).",
            "`dict` e `set` usam tabela hash: busca/inserção/remoção são `O(1)` em média e `O(n)` no pior caso; `dict` mantém ordem de inserção (3.7+).",
            "Pilha = LIFO (`list`); Fila = FIFO (`deque`); Heap = fila de prioridade (`heapq`, min-heap `O(log n)`).",
            "Percurso Em-ordem (*In-order*) em uma BST produz os elementos em ordem crescente; BST sem balanceamento tem pior caso `O(n)`.",
            "Busca Binária exige coleção ordenada e roda em `O(log n)` (módulo `bisect` na biblioteca padrão).",
            "Timsort (nativo do Python) combina Merge Sort + Insertion Sort: estável, `O(n)` no melhor caso e `O(n log n)` no pior caso. `list.sort()` retorna `None`.",
        ],
    },

    # =========================================================================
    # MÓDULO TI-03 — POO EM PYTHON, SOLID E PADRÕES GOF
    # =========================================================================
    {
        "id": "ti-03",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 3,
        "title": "Orientação a Objetos em Python, SOLID e Padrões de Projeto",
        "subtitle": "Classes, encapsulamento, herança múltipla e MRO (C3), métodos especiais (dunder methods), dataclasses, classes abstratas (ABC), princípios SOLID e padrões GoF",
        "priority": "Alta",
        "estimated_minutes": 60,
        "edital_items": [
            "POO em Python: classes, objetos, atributos de classe vs instância, @property, @classmethod e @staticmethod",
            "Encapsulamento (_protegido, desfiguração de nome / __name_mangling), herança simples/múltipla, MRO (C3) e super()",
            "Polimorfismo, tipagem pato (duck typing), métodos especiais (dunder methods), dataclasses e classes abstratas (ABC / @abstractmethod)",
            "Princípios SOLID aplicados ao desenvolvimento em Python",
            "Padrões de Projeto GoF: Criacionais, Estruturais e Comportamentais",
        ],
        "sections": [
            {
                "id": "ti-03-s1",
                "heading": "1. Classes, Métodos de Classe/Estáticos e Encapsulamento em Python",
                "body_md": r"""Em Python, tudo é objeto — inclusive classes, funções e módulos.

### Atributos de Classe vs. Atributos de Instância
- **Atributo de classe**: definido diretamente no corpo da classe e **compartilhado** por todas as instâncias. (Cuidado extremo ao usar lista/dicionário mutável como atributo de classe!)
- **Atributo de instância**: criado em `self.atributo` (geralmente dentro de `__init__`), exclusivo de cada objeto.

### Tipos de Métodos em uma Classe

| Tipo | Decorador (*Decorator*) | Primeiro Parâmetro | Uso Típico |
| :--- | :--- | :---: | :--- |
| **Método de instância** | (nenhum) | `self` (a instância) | Lê/modifica estado do objeto |
| **Método de classe** | `@classmethod` | `cls` (a classe) | Construtores alternativos (*factory methods*), respeita subclasses |
| **Método estático** | `@staticmethod` | (nenhum obrigatório) | Função utilitária agrupada semanticamente na classe |

### Encapsulamento e Convenções de Visibilidade
Python **não** possui modificadores rígidos como `private` de Java/C#; adota convenções e desfiguração de nome (*name mangling*):
- `nome`: **público**.
- `_nome` (um sublinhado): **protegido / interno por convenção** (avisa outros desenvolvedores para não acessarem diretamente, mas o interpretador não bloqueia).
- `__nome` (dois sublinhados à esquerda, sem dois à direita): ativa a **desfiguração de nome (*Name Mangling*)** — o interpretador renomeia internamente para `_NomeDaClasse__nome` para evitar colisões acidentais em subclasses (ainda acessível, porém desencorajado).
- **`@property`**: forma idiomática de expor leitura e escrita controladas (*getters/setters*) mantendo a sintaxe de atributo (`conta.saldo`) com validação encapsulada.

```python
class Conta:
    taxa_padrao: float = 0.01  # atributo de classe

    def __init__(self, titular: str, saldo: float = 0.0) -> None:
        self.titular = titular
        self._saldo = saldo          # convenção protegido
        self.__codigo = "SEC-01"     # name mangling -> _Conta__codigo

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("Saldo não pode ser negativo")
        self._saldo = valor

    @classmethod
    def criar_zerada(cls, titular: str) -> "Conta":
        return cls(titular, 0.0)

    @staticmethod
    def validar_cpf_tamanho(cpf: str) -> bool:
        return len(cpf) == 11 and cpf.isdigit()
```""",
                "fundatec_trap": "A FUNDATEC costuma afirmar que o duplo sublinhado (`__atributo`) torna o atributo estritamente inacessível fora da classe — FALSO! Ele apenas aplica **desfiguração de nome (*name mangling*)** (`_Classe__atributo`), prevenindo colisão em herança, mas não garante privacidade absoluta em tempo de execução.",
            },
            {
                "id": "ti-03-s2",
                "heading": "2. Herança Múltipla, MRO (Ordem de Resolução de Métodos / C3), super() e Polimorfismo",
                "body_md": r"""Python suporta **herança múltipla** (muito usada em classes acessórias combináveis — *Mixins*). Para resolver o clássico **Problema do Diamante** de forma determinística e monotônica, o Python 3 utiliza o algoritmo de **Linearização C3** para calcular a **MRO** (*Method Resolution Order* — Ordem de Resolução de Métodos), consultável via `Classe.__mro__` ou `Classe.mro()`.

### Regras Intuitivas da MRO (C3)
1. Uma subclasse sempre aparece **antes** de suas superclasses.
2. A ordem declarada dos pais da esquerda para a direita é preservada (`class D(B, C):` visita `B` antes de `C`).
3. Em um diamante (`A` topo; `B(A)` e `C(A)`; `D(B, C)`), a base comum `A` só é visitada **após todas as subclasses que herdam dela**: **`D -> B -> C -> A -> object`**.

```python
class A:
    def saudacao(self) -> str:
        return "A"

class B(A):
    def saudacao(self) -> str:
        return "B->" + super().saudacao()

class C(A):
    def saudacao(self) -> str:
        return "C->" + super().saudacao()

class D(B, C):
    def saudacao(self) -> str:
        return "D->" + super().saudacao()

print([cls.__name__ for cls in D.__mro__])  # ['D', 'B', 'C', 'A', 'object']
print(D().saudacao())                       # D->B->C->A
```

> **Atenção ao `super()`**: `super()` **não** chama necessariamente a classe pai direta na declaração; ele delega para a **próxima classe na MRO da instância (`type(self)`)**! No exemplo acima, `super()` dentro de `B` chama `C.saudacao()` (e não `A.saudacao()`), viabilizando herança múltipla cooperativa.

### Polimorfismo e Tipagem Pato (*Duck Typing*)
- **Polimorfismo por herança (sobrescrita)**: subclasses redefinem métodos da superclasse com a mesma assinatura.
- **Tipagem Pato (*Duck Typing*)**: *"Se anda como pato e grasna como pato, então é um pato."* Em Python, não é obrigatório herdar de uma mesma classe base para ser polimórfico — basta implementar os métodos esperados (ou satisfazer um `typing.Protocol`).""",
                "fundatec_trap": "Pegadinha fortíssima sobre MRO em herança diamante (`class D(B, C)` onde `B(A)` e `C(A)`): muitos candidatos respondem busca em profundidade pura `D -> B -> A -> C`. ERRADO! Pela **Linearização C3**, `A` só vem depois de `B` e `C`: **`D -> B -> C -> A -> object`**.",
            },
            {
                "id": "ti-03-s3",
                "heading": "3. Métodos Especiais (Dunder Methods), Dataclasses e Classes Abstratas (ABC)",
                "body_md": r"""### Métodos Especiais (*Dunder / Magic Methods* — duplo sublinhado)
Permitem integrar classes customizadas ao modelo de dados do Python (operadores, `len()`, `for`, `with`, cálculo de hash):

| Método | Ativado por | Papel |
| :--- | :--- | :--- |
| `__new__(cls, ...)` | Criação do objeto | Aloca e retorna a nova instância (antes de `__init__`) |
| `__init__(self, ...)` | Inicialização | Configura os atributos da instância já criada (retorna `None`) |
| `__repr__(self)` | `repr(obj)`, depuração (*debug*) | Representação oficial/não ambígua (para desenvolvedores) |
| `__str__(self)` | `str(obj)`, `print()` | Representação amigável ao usuário (se ausente, usa `__repr__` como reserva/*fallback*) |
| `__eq__` / `__hash__` | `==`, uso em `dict`/`set` | Igualdade de valor e hash (definir `__eq__` zera `__hash__` por padrão!) |
| `__len__` / `__getitem__` | `len(obj)`, `obj[i]` | Comportamento de sequência/contêiner |
| `__call__(self, ...)` | `obj(...)` | Torna a instância chamável como função |

### `@dataclass` (PEP 557)
Gera automaticamente `__init__`, `__repr__` e `__eq__` (além de ordenação com `order=True`, imutabilidade/hashabilidade com `frozen=True` e menor consumo de memória com `slots=True` no Python 3.10+):

```python
from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)
class ItemPedido:
    sku: str
    preco: float
    tags: tuple[str, ...] = field(default_factory=tuple)
```

### Classes Abstratas (`abc.ABC`) e `@abstractmethod`
Uma classe que herda de `ABC` e possui ao menos um método decorado com `@abstractmethod` **não pode ser instanciada diretamente** (lança `TypeError`). Qualquer subclasse concreta precisa sobrescrever todos os métodos abstratos para poder ser instanciada.

```python
from abc import ABC, abstractmethod

class Notificador(ABC):
    @abstractmethod
    def enviar(self, destinatario: str, mensagem: str) -> None:
        ...

class EmailNotificador(Notificador):
    def enviar(self, destinatario: str, mensagem: str) -> None:
        print(f"Email para {destinatario}: {mensagem}")

# Notificador()  -> TypeError: Can't instantiate abstract class Notificador
```""",
                "fundatec_trap": "Duas pegadinhas de nível sênior: (1) em `@dataclass`, jamais escreva `itens: list[str] = []` (lança `ValueError` porque mutáveis exigem `field(default_factory=list)`); (2) uma classe que herda de `ABC` mas **não** tem nenhum `@abstractmethod` **PODE** ser instanciada normalmente — é a presença de pelo menos um método abstrato não implementado que impede a instanciação.",
            },
            {
                "id": "ti-03-s4",
                "heading": "4. Princípios SOLID Aplicados ao Python",
                "body_md": r"""Os cinco princípios SOLID (sistematizados por Robert C. Martin) orientam projetos orientados a objetos coesos, desacoplados e fáceis de manter:

| Sigla | Princípio | Ideia Central | Violação Típica |
| :---: | :--- | :--- | :--- |
| **S** | **SRP** — Responsabilidade Única (*Single Responsibility*) | Uma classe deve ter apenas **um motivo para mudar** (alta coesão) | Classe `Pedido` que calcula imposto, salva no PostgreSQL e envia e-mail |
| **O** | **OCP** — Aberto/Fechado (*Open/Closed*) | **Aberta para extensão**, **fechada para modificação** | Cadeia gigante de `if/elif tipo == ...` editada a cada nova regra de desconto |
| **L** | **LSP** — Substituição de Liskov (*Liskov Substitution*) | Subtipos devem poder **substituir** seus tipos base sem quebrar o comportamento esperado | `Quadrado(Retangulo)` que quebra a invariante de largura/altura independentes; ou `Pinguim(Ave)` lançando `NotImplementedError` em `voar()` |
| **I** | **ISP** — Segregação de Interfaces (*Interface Segregation*) | Clientes não devem depender de interfaces com métodos que não utilizam (prefira interfaces pequenas e coesas) | Interface `ImpressoraMultifuncional` forçando impressora simples a implementar `escanear()` e `enviar_fax()` |
| **D** | **DIP** — Inversão de Dependência (*Dependency Inversion*) | Módulos de alto nível e baixo nível devem depender de **abstrações** (`ABC`/`Protocol`), não de implementações concretas | `ServicoPagamento` instanciando diretamente `StripeClient()` dentro de `__init__` |

```python
from typing import Protocol

# DIP + OCP + ISP com Protocol em Python
class RepositorioUsuarios(Protocol):
    def salvar(self, email: str) -> None: ...

class ServicoCadastro:
    def __init__(self, repo: RepositorioUsuarios) -> None:
        self._repo = repo  # Injeção de dependência via abstração (DIP)

    def registrar(self, email: str) -> None:
        self._repo.salvar(email.strip().lower())
```""",
                "fundatec_trap": "A FUNDATEC adora trocar **DIP** (Inversão de Dependência — *Dependency Inversion Principle*) por **ISP** ou confundir **OCP** com **LSP**. Memorize a palavra-chave de cada letra: **S** = um motivo para mudar; **O** = estender sem modificar código existente; **L** = subclasse substituível pela superclasse sem surpresas/quebra de contrato; **I** = quebrar interfaces gordas em específicas; **D** = depender de abstrações (não de classes concretas).",
            },
            {
                "id": "ti-03-s5",
                "heading": "5. Padrões de Projeto GoF (Criacionais, Estruturais e Comportamentais)",
                "body_md": r"""O catálogo clássico da Gangue dos Quatro (*Gang of Four* — Gamma, Helm, Johnson, Vlissides) divide 23 padrões em **3 categorias**. A FUNDATEC cobra frequentemente tanto a **categoria** de cada padrão quanto o **problema** que ele resolve.

### Mapa Essencial dos Padrões GoF

| Categoria | Padrão | Propósito Central |
| :--- | :--- | :--- |
| **Criacional** | **Singleton** *(Instância Única)* | Garante apenas uma instância da classe e ponto global de acesso (em Python, módulos já atuam como singletons naturais) |
| **Criacional** | **Factory Method** *(Método Fábrica)* | Define interface para criar um objeto, deixando subclasses decidirem qual classe instanciar |
| **Criacional** | **Abstract Factory** *(Fábrica Abstrata)* | Cria **famílias de objetos relacionados** sem especificar suas classes concretas |
| **Criacional** | **Builder** *(Construtor)* | Separa a construção passo a passo de um objeto complexo da sua representação |
| **Criacional** | **Prototype** *(Protótipo)* | Cria novos objetos clonando uma instância protótipo (`copy.deepcopy`) |
| **Estrutural** | **Adapter** *(Adaptador)* | Converte a interface de uma classe em outra esperada pelo cliente (compatibiliza interfaces incompatíveis) |
| **Estrutural** | **Decorator** *(Decorador)* | Adiciona responsabilidades a um objeto **dinamicamente**, como alternativa flexível à herança |
| **Estrutural** | **Facade** *(Fachada)* | Fornece uma **interface unificada e simplificada** para um subsistema complexo |
| **Estrutural** | **Proxy** *(Representante)* | Fornece um substituto/representante para controlar acesso, cache ou carregamento sob demanda (*lazy loading*) de outro objeto |
| **Estrutural** | **Composite** *(Composição em Árvore)* | Compõe objetos em **estruturas de árvore** (parte-todo) tratando folhas e compostos uniformemente |
| **Comportamental** | **Strategy** *(Estratégia)* | Encapsula uma família de algoritmos intercambiáveis (evita `if/elif` e favorece OCP) |
| **Comportamental** | **Observer** *(Observador)* | Define dependência um-para-muitos: quando o sujeito muda de estado, todos os observadores são notificados |
| **Comportamental** | **Template Method** *(Método Modelo)* | Define o esqueleto de um algoritmo na superclasse, delegando passos específicos para subclasses |
| **Comportamental** | **Command** *(Comando)* | Encapsula uma solicitação como objeto (suporta filas, logs e desfazer/refazer — *undo/redo*) |
| **Comportamental** | **State** *(Estado)* | Permite que um objeto altere seu comportamento quando seu estado interno muda |
| **Comportamental** | **Iterator** *(Iterador)* | Fornece acesso sequencial aos elementos de uma coleção sem expor sua representação interna |

```python
from typing import Callable

# Strategy idiomático em Python usando funções de primeira classe (Callable)
EstrategiaFrete = Callable[[float], float]

def frete_normal(peso: float) -> float:
    return 10.0 + 2.0 * peso

def frete_expresso(peso: float) -> float:
    return 25.0 + 5.0 * peso

def calcular_envio(peso: float, estrategia: EstrategiaFrete) -> float:
    return estrategia(peso)
```""",
                "fundatec_trap": "Três confusões clássicas exploradas em prova: (1) **Adapter vs. Facade** — Adapter faz duas interfaces incompatíveis conversarem; Facade cria uma fachada simples sobre vários subsistemas complexos; (2) **Decorator vs. Proxy** — Decorator acrescenta funcionalidades dinamicamente; Proxy mantém a mesma interface para controlar acesso/cache/carregamento sob demanda (*lazy loading*); (3) **Strategy vs. Template Method** — Strategy usa **composição** para trocar o algoritmo inteiro; Template Method usa **herança** para sobrescrever passos específicos de um algoritmo fixo.",
            },
        ],
        "quick_review": [
            "`@classmethod` recebe `cls` (fábricas alternativas respeitando herança); `@staticmethod` não recebe `self` nem `cls`.",
            "`_attr` é convenção de uso interno; `__attr` aplica desfiguração de nome (*name mangling*: `_Classe__attr`), não privacidade absoluta.",
            "Herança múltipla em Python segue MRO via **Linearização C3**: no diamante `D(B, C)` com `B(A)` e `C(A)`, a ordem é `D -> B -> C -> A -> object`.",
            "`super()` delega à próxima classe da **MRO** da instância, não necessariamente ao pai direto.",
            "`__new__` cria e retorna a instância; `__init__` apenas a inicializa e retorna `None`. Definir `__eq__` sem `__hash__` torna o objeto inapto para hash (*unhashable*).",
            "Em `@dataclass`, campos mutáveis exigem `field(default_factory=...)`; `ABC` só bloqueia instanciação se houver `@abstractmethod` pendente.",
            "SOLID: **S** (1 motivo p/ mudar), **O** (estender sem modificar), **L** (substituição de subtipos), **I** (interfaces coesas), **D** (depender de abstrações).",
            "GoF: Criacionais (Singleton, Factory, Builder), Estruturais (Adapter, Decorator, Facade, Proxy, Composite), Comportamentais (Strategy, Observer, Template Method, Command, State).",
        ],
    },

    # =========================================================================
    # MÓDULO TI-04 — DESENVOLVIMENTO WEB, APIS PYTHON E FRONT-END
    # =========================================================================
    {
        "id": "ti-04",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 4,
        "title": "Desenvolvimento Web, APIs em Python (Django, Flask, FastAPI) e Front-end",
        "subtitle": "HTTP, CORS, MVC vs MVT, Django, Flask, FastAPI + Pydantic, REST vs GraphQL, arquiteturas e HTML5/CSS3/JS/Fetch",
        "priority": "Alta",
        "estimated_minutes": 65,
        "edital_items": [
            "Protocolo HTTP/HTTPS: métodos, idempotência, códigos de status (status codes), cabeçalhos, cookies e CORS",
            "Frameworks web Python: Django (arquitetura MVT), Flask e FastAPI com Pydantic",
            "APIs RESTful vs GraphQL; arquitetura em camadas e microsserviços",
            "Front-end: HTML5 semântico, CSS3 (Flexbox, Grid, responsividade), JavaScript ES6+ e AJAX/Fetch API",
        ],
        "sections": [
            {
                "id": "ti-04-s1",
                "heading": "1. Protocolo HTTP/HTTPS: Métodos, Idempotência, Códigos de Status (Status Codes), Cookies e CORS",
                "body_md": r"""HTTP (*Hypertext Transfer Protocol*) é um protocolo cliente-servidor da camada de aplicação, originalmente **sem estado (*stateless*)** — cada requisição carrega todas as informações necessárias para ser compreendida (sessões são simuladas com cookies ou tokens).

### Verbos HTTP: Segurança e Idempotência
- **Método Seguro (*Safe*)**: não altera o estado do servidor (apenas leitura).
- **Método Idempotente**: executar a mesma requisição 1 vez ou N vezes produz o **mesmo estado final** no servidor.

| Método | Finalidade | Seguro? | Idempotente? | Corpo na Requisição? |
| :--- | :--- | :---: | :---: | :---: |
| `GET` | Recupera representação de um recurso | Sim | Sim | Não recomendado |
| `HEAD` | Igual ao `GET`, porém retorna **apenas cabeçalhos** (sem corpo/*body*) | Sim | Sim | Não |
| `OPTIONS` | Consulta métodos suportados / pré-verificação (*preflight*) CORS | Sim | Sim | Não |
| `POST` | Cria recurso subordinado ou processa ação | Não | **Não** | Sim |
| `PUT` | Substitui **integralmente** o recurso na URI informada | Não | **Sim** | Sim |
| `PATCH` | Atualização **parcial** de um recurso | Não | Não garantido* | Sim |
| `DELETE` | Remove o recurso identificado pela URI | Não | **Sim** | Opcional |

*\*`PATCH` pode ser projetado para ser idempotente (ex.: definir `status="ativo"`), mas não é idempotente por especificação (ex.: incrementar contador).*

### Códigos de Status HTTP (*Status Codes*) mais Cobrados pela FUNDATEC
- **`2xx` (Sucesso)**: `200 OK` (sucesso padrão), `201 Created` (criado — novo recurso via POST), `202 Accepted` (aceito — processamento assíncrono), `204 No Content` (sem conteúdo — sucesso sem corpo, comum em DELETE/PUT).
- **`3xx` (Redirecionamento)**: `301 Moved Permanently` (movido permanentemente), `302 Found` (redirecionamento temporário), `304 Not Modified` (não modificado — cache válido via `ETag`/`If-None-Match`).
- **`4xx` (Erro do Cliente)**: `400 Bad Request` (requisição malformada), **`401 Unauthorized`** (não autenticado — falta ou erro de credencial), **`403 Forbidden`** (proibido — autenticado, mas sem permissão), `404 Not Found` (não encontrado), `405 Method Not Allowed` (método não permitido), `409 Conflict` (conflito de estado), **`422 Unprocessable Entity`** (entidade não processável — padrão do FastAPI para erro de validação semântica/Pydantic), `429 Too Many Requests` (muitas requisições — limite de taxa excedido).
- **`5xx` (Erro do Servidor)**: `500 Internal Server Error` (erro interno), `502 Bad Gateway` (gateway inválido — resposta ruim do servidor interno/*upstream*), `503 Service Unavailable` (serviço indisponível), `504 Gateway Timeout` (tempo esgotado no gateway).

### Cabeçalhos (*Headers*) Essenciais e Cookies
- **Cabeçalhos de conteúdo e autenticação**: `Content-Type` (formato do corpo enviado, ex.: `application/json`), `Accept` (formato aceito na resposta), `Authorization` (credenciais, ex.: `Bearer <token>`), `Cache-Control` (regras de cache).
- **Cookies (`Set-Cookie` / `Cookie`)**: pequenos pares chave-valor armazenados no navegador para manter sessão ou preferências entre requisições HTTP. Em segurança web, usam os atributos **`HttpOnly`** (bloqueia leitura por JavaScript), **`Secure`** (só envia em HTTPS) e **`SameSite`** (`Strict`/`Lax`, mitiga CSRF).

### CORS (*Cross-Origin Resource Sharing* — Compartilhamento de Recursos entre Origens)
Por padrão, navegadores aplicam a **Política de Mesma Origem (*Same-Origin Policy* — SOP)**, bloqueando scripts de uma origem (`esquema + domínio + porta`) de ler respostas de outra origem. O **CORS** usa cabeçalhos HTTP enviados pelo **servidor** (`Access-Control-Allow-Origin`, `Access-Control-Allow-Methods`, `Access-Control-Allow-Headers`) para autorizar origens específicas. Requisições não simples (ex.: `PUT`, `DELETE` ou com cabeçalho `Authorization` / `Content-Type: application/json`) disparam uma requisição preliminar de **pré-verificação (*preflight* com método `OPTIONS`)**.""",
                "fundatec_trap": "Duas pegadinhas garantidas: (1) **`401 Unauthorized` vs `403 Forbidden`** — apesar do nome histórico, `401` significa **falha de autenticação** (quem é você?), enquanto `403` significa **falha de autorização** (sei quem você é, mas você não pode acessar); (2) afirmar que CORS protege o servidor contra ataques via `curl`/Postman — FALSO! **CORS é imposto pelo navegador**, não pelo servidor.",
            },
            {
                "id": "ti-04-s2",
                "heading": "2. Frameworks Python: Django (MVT), Flask e FastAPI + Pydantic",
                "body_md": r"""### Comparativo Arquitetural: Django vs. Flask vs. FastAPI

| Critério | Django | Flask | FastAPI |
| :--- | :--- | :--- | :--- |
| **Filosofia** | Completo de fábrica (*Batteries included*) | Microframework minimalista | Moderno, focado em APIs de alta performance |
| **Padrão** | **MVT** (*Model-View-Template* — Modelo-Visão-Template) | Flexível (rotas + módulos/*Blueprints*) | Baseado em Starlette + Pydantic + OpenAPI |
| **Interface** | WSGI e ASGI (3.0+) | WSGI (suporte assíncrono básico) | **ASGI nativo** (`async`/`await`) |
| **ORM / Admin** | ORM integrado + painel Admin automático | Externo (ex.: SQLAlchemy) | Externo (SQLAlchemy, SQLModel, Tortoise) |
| **Validação / Docs** | Forms / Serializers (DRF) | Extensões (Marshmallow/Pydantic) | **Pydantic integrado** + Swagger/ReDoc automáticos |

### MVC vs. MVT no Django
No padrão **MVT** do Django, o próprio framework (roteador `urls.py` + camada intermediária/*middleware*) exerce o papel do Controlador (*Controller*) do MVC clássico:
- **Model**: camada de dados e regras de domínio (mapeada ao banco via Django ORM).
- **View**: recebe `HttpRequest`, coordena lógica de negócio/Models e retorna `HttpResponse` (corresponde conceitualmente ao *Controller* do MVC).
- **Template**: camada de apresentação HTML com linguagem de templates do Django (corresponde à *View* do MVC).

### FastAPI + Pydantic + Injeção de Dependências na Prática
```python
from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="API IFFar")

class AlunoCreate(BaseModel):
    nome: str = Field(min_length=3, max_length=120)
    matricula: str = Field(pattern=r"^\d{8}$")
    ativo: bool = True

def obter_usuario_atual() -> str:
    return "admin@iffar.edu.br"

@app.post("/alunos", status_code=status.HTTP_201_CREATED)
async def criar_aluno(
    payload: AlunoCreate,
    operador: str = Depends(obter_usuario_atual),
) -> dict[str, object]:
    if payload.matricula == "00000000":
        raise HTTPException(status_code=409, detail="Matrícula reservada")
    return {"criado_por": operador, "aluno": payload.model_dump()}
```

### Flask Essencial (Rotas e Blueprints)
No Flask, **Blueprints** permitem modularizar rotas, templates e estáticos em componentes reutilizáveis. O Flask trabalha com **Contexto de Aplicação** (`current_app`, `g`) e **Contexto de Requisição** (`request`, `session`).""",
                "fundatec_trap": "Clássico da FUNDATEC sobre Django MVT: dizer que a **View** do Django equivale à **View** do MVC tradicional! ERRADO: no Django, a **View** equivale ao **Controller** do MVC (controla fluxo e lógica da requisição), enquanto o **Template** equivale à **View** do MVC (apresentação).",
            },
            {
                "id": "ti-04-s3",
                "heading": "3. APIs RESTful vs. GraphQL e Arquitetura em Camadas / Microsserviços",
                "body_md": r"""### Princípios REST (Roy Fielding)
Uma API verdadeiramente RESTful respeita 6 restrições arquiteturais:
1. **Cliente-Servidor**: separação clara entre interface do usuário e armazenamento/lógica.
2. **Stateless (Sem estado)**: o servidor não armazena contexto de sessão do cliente entre requisições.
3. **Cacheável**: respostas devem indicar explicitamente se podem ou não ser cacheadas (`Cache-Control`, `ETag`).
4. **Interface Uniforme**: recursos identificados por URIs (substantivos no plural: `/api/v1/cursos/42`), manipulação via representações (JSON), mensagens autodescritivas e **HATEOAS** (*Hypermedia as the Engine of Application State* — links hipermídia na resposta indicando as próximas transições de estado).
5. **Sistema em Camadas**: proxies, balanceadores e gateways podem ser interpostos transparentemente.
6. **Código sob Demanda** *(única restrição opcional)*: envio de código executável ao cliente.

### REST vs. GraphQL

| Aspecto | REST | GraphQL |
| :--- | :--- | :--- |
| **Rotas (*Endpoints*)** | Múltiplos pontos de extremidade (*endpoints*) baseados em recursos (`/users`, `/posts`) | **Ponto de extremidade (*endpoint*) único** (geralmente `POST /graphql`) |
| **Formato da resposta** | Definido pelo servidor (risco de excesso de dados — *over-fetching* — ou falta — *under-fetching*) | **Definido pelo cliente** na consulta (recebe exatamente os campos pedidos) |
| **Operações** | Verbos HTTP (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) | **Query** (consulta/leitura), **Mutation** (mutação/escrita), **Subscription** (assinatura em tempo real) |
| **Tipagem / Contrato** | Opcional (OpenAPI / JSON Schema) | **Fortemente tipado por Esquema (*Schema / SDL*)** nativo |
| **Cache HTTP** | Simples e nativo via `GET` + URL + CDNs | Mais complexo (requer cache normalizado no cliente/servidor) |
| **Status HTTP** | Semântico (`200`, `201`, `404`, `422`) | Frequentemente retorna `200 OK` com lista `errors` no JSON |

### Arquitetura em Camadas vs. Microsserviços
- **Arquitetura em Camadas**: organiza o sistema horizontalmente (ex.: Apresentação/API → Aplicação/Serviços → Domínio → Infraestrutura/Persistência), facilitando manutenção e testes.
- **Microsserviços**: decompõe o sistema em serviços pequenos, **implantáveis de forma independente**, organizados por capacidades de negócio e com **banco de dados próprio por serviço** (*Database per Service*). Trazem escalabilidade independente e resiliência isolada, mas adicionam complexidade operacional: comunicação em rede (REST/gRPC ou filas como RabbitMQ/Kafka), consistência eventual, rastreamento distribuído e governança.""",
                "fundatec_trap": "Atenção à pegadinha sobre GraphQL: afirmar que GraphQL é um banco de dados de grafos (como Neo4j) ou que ele substitui SQL — FALSO! GraphQL é uma **linguagem de consulta e motor de execução (*runtime*) para APIs**, agnóstica ao banco de dados. Em microsserviços, compartilhar uma única base de dados relacional entre todos os serviços é um **anti-padrão** (cria acoplamento forte em nível de esquema).",
            },
            {
                "id": "ti-04-s4",
                "heading": "4. Front-end Essencial: HTML5 Semântico e CSS3 Moderno",
                "body_md": r"""### HTML5 Semântico e Acessibilidade
HTML5 introduziu elementos com significado estrutural que melhoram acessibilidade (leitores de tela), SEO e legibilidade do código:
- `<header>`, `<nav>`, `<main>` (conteúdo principal único da página), `<section>` (agrupamento temático com título), `<article>` (conteúdo independente/reutilizável), `<aside>` (conteúdo tangencial/lateral) e `<footer>`.
- **Formulários nativos**: tipos `email`, `date`, `number`, `url`, `tel`, atributos `required`, `minlength`, `pattern` e associação obrigatória de `<label for="campo">` com `<input id="campo">`.
- **Acessibilidade (WAI-ARIA)**: use HTML semântico primeiro (`<button>` em vez de `<div onclick>`); complemente com `aria-label`, `aria-expanded`, `aria-live` quando necessário.

### CSS3: Modelo de Caixa (*Box Model*), Especificidade, Flexbox e Grid
- **Modelo de Caixa (*Box Model*)**: conteúdo (`content`) → preenchimento interno (`padding`) → borda (`border`) → margem externa (`margin`). Com **`box-sizing: border-box`**, `width` e `height` passam a incluir `padding` e `border` (evitando estouro de layout).
- **Hierarquia de Especificidade** (da maior para a menor): estilo *inline* (`1,0,0,0`) > ID `#id` (`0,1,0,0`) > Classe `.cls` / pseudo-classe `:hover` / atributo `[type]` (`0,0,1,0`) > Elemento `div` / pseudo-elemento `::before` (`0,0,0,1`). `!important` sobrescreve a cascata, mas deve ser evitado.
- **Flexbox vs. CSS Grid**:
  - **Flexbox (`display: flex`)**: layout **unidimensional** (uma linha **ou** uma coluna por vez — ideal para barras de navegação, alinhamento de botões, cartões em linha).
  - **CSS Grid (`display: grid`)**: layout **bidimensional** (controla linhas **e** colunas simultaneamente — ideal para a estrutura macro da página e painéis).
- **Responsividade**: `<meta name="viewport" content="width=device-width, initial-scale=1.0">`, unidades relativas (`rem`, `%`, `vw`/`vh`) e `@media (max-width: 768px)` (a abordagem começando pelo celular — *mobile-first* — usa `min-width`).""",
                "fundatec_trap": "A diferença entre **Flexbox** e **CSS Grid** cai com frequência: Flexbox é **unidimensional** (eixo principal + eixo cruzado), enquanto Grid é **bidimensional** (linhas e colunas ao mesmo tempo). Outra pegadinha: no Box Model padrão (`content-box`), `width: 200px` + `padding: 20px` + `border: 2px` resulta em largura total de **244px** (200 + 20*2 + 2*2); apenas com `border-box` a largura total permanece 200px.",
            },
            {
                "id": "ti-04-s5",
                "heading": "5. JavaScript Moderno (ES6+), DOM e AJAX / Fetch API",
                "body_md": r"""### Fundamentos ES6+
- **Declaração de variáveis**:
  - `var`: escopo de **função**, sofre içamento (*hoisting*, inicializado como `undefined` — evite!).
  - `let` e `const`: escopo de **bloco** (`{}`), ficam na Zona Morta Temporal (*Temporal Dead Zone*) até a linha de declaração. `const` impede **reatribuição** da referência, mas **não torna objetos ou vetores (*arrays*) imutáveis** (propriedades internas ainda podem ser modificadas).
- **Igualdade estrita**: prefira `===` e `!==` (comparam valor **e** tipo, sem coerção implícita como `0 == "0"` -> `true`).
- **Funções de seta (*Arrow functions*)** (`(x) => x * 2`): sintaxe concisa e **não possuem `this` próprio** (herdam o `this` do escopo léxico envolvente).

### DOM, Eventos e Assincronicidade (`Promise`, `async`/`await`, `fetch`)
O JavaScript no navegador executa em **linha única (*single-thread*) com Laço de Eventos (*Event Loop*)**, priorizando **Microtarefas (*Microtasks*)** (retornos de `Promise.then`, `queueMicrotask`) antes de **Macrotarefas (*Macrotasks*)** (`setTimeout`, eventos de I/O).

```javascript
// Fetch API com async/await e tratamento correto de erros HTTP
async function carregarAlunos(apiUrl) {
  try {
    const response = await fetch(apiUrl, {
      method: "GET",
      headers: { Accept: "application/json" },
    });

    // ATENÇÃO: fetch() só rejeita a Promise em falha de REDE/CORS!
    // Status 404 ou 500 resolvem a Promise com response.ok === false.
    if (!response.ok) {
      throw new Error(`Erro HTTP ${response.status}`);
    }

    const dados = await response.json();
    return dados;
  } catch (erro) {
    console.error("Falha ao buscar alunos:", erro.message);
    throw erro;
  }
}
```

- **AJAX**: técnica de atualização assíncrona parcial da página sem recarregá-la integralmente (historicamente com `XMLHttpRequest`, hoje modernizada pela **`Fetch API`** baseada em promessas assíncronas / *Promises*).
- **Delegação de Eventos (*Event Delegation*)**: anexar um único `addEventListener` a um elemento pai aproveitando a propagação de baixo para cima (**borbulhamento / *bubbling***) de eventos, reduzindo uso de memória e funcionando para elementos criados dinamicamente.""",
                "fundatec_trap": "A armadilha nº 1 da Fetch API em JavaScript: afirmar que uma resposta HTTP `404` ou `500` faz a Promise de `fetch()` cair automaticamente no bloco `catch`! **FALSO**: `fetch()` só rejeita em falhas de rede/conexão/abort; para erros HTTP `4xx`/`5xx`, é obrigatório verificar **`if (!response.ok)`**. Outra pegadinha: `const obj = {a: 1}; obj.a = 2;` é totalmente **válido** em JS.",
            },
        ],
        "quick_review": [
            "HTTP seguro = não altera estado (`GET`, `HEAD`, `OPTIONS`); idempotente = repetir produz o mesmo estado (`GET`, `PUT`, `DELETE`; `POST` NÃO é idempotente).",
            "`401 Unauthorized` = falha de autenticação; `403 Forbidden` = autenticado sem autorização; `422` = erro de validação (padrão FastAPI/Pydantic).",
            "CORS é uma política aplicada pelo **navegador** a partir de cabeçalhos enviados pelo servidor (`Access-Control-Allow-Origin`), com pré-verificação (*preflight*) `OPTIONS` em requisições não simples.",
            "Django usa **MVT**: `View` equivale ao `Controller` do MVC e `Template` equivale à `View` do MVC.",
            "FastAPI é nativamente **ASGI** (`async`/`await`), usa **Pydantic** para validação/serialização, `Depends` para injeção de dependências e gera OpenAPI/Swagger automaticamente.",
            "GraphQL usa ponto de extremidade (*endpoint*) único e esquema tipado (Queries/leituras, Mutations/escritas, Subscriptions/tempo real), eliminando excesso (*over-fetching*) e falta (*under-fetching*) de dados, mas com cache HTTP menos trivial que REST.",
            "CSS: Flexbox é unidimensional (linha OU coluna); Grid é bidimensional (linhas E colunas); `box-sizing: border-box` inclui padding e border na largura.",
            "JS: `let`/`const` têm escopo de bloco; `fetch()` NÃO rejeita em HTTP 404/500 (verifique `response.ok`); Microtarefas (*Microtasks* — Promises) rodam antes de Macrotarefas (*Macrotasks* — `setTimeout`).",
        ],
    },

    # =========================================================================
    # MÓDULO TI-05 — BANCO DE DADOS, MODELAGEM, SQL, ORM E NOSQL
    # =========================================================================
    {
        "id": "ti-05",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 5,
        "title": "Banco de Dados, Modelagem ER, Normalização, SQL, ORM e NoSQL",
        "subtitle": "MER/DER, 1FN a BCNF, SQL completo, índices, EXPLAIN, transações ACID, SQLAlchemy, Django ORM, NoSQL e Teorema CAP",
        "priority": "Alta",
        "estimated_minutes": 65,
        "edital_items": [
            "Modelagem Entidade-Relacionamento (MER/DER), chaves e Normalização (1FN, 2FN, 3FN e BCNF)",
            "Linguagem SQL (DDL, DML, DCL, TCL), JOINs, GROUP BY/HAVING, subconsultas e CTEs",
            "Índices (B-Tree, Hash), planos de execução (EXPLAIN), transações ACID e níveis de isolamento",
            "ORMs em Python (SQLAlchemy e Django ORM), problema N+1, select_related vs prefetch_related",
            "Bancos de dados NoSQL (4 modelos) e Teorema CAP",
        ],
        "sections": [
            {
                "id": "ti-05-s1",
                "heading": "1. Modelagem ER (MER/DER), Chaves e Normalização (1FN, 2FN, 3FN e BCNF)",
                "body_md": r"""### Modelagem Conceitual (MER/DER) e Chaves
- **Entidade Forte vs. Entidade Fraca**: entidade forte possui chave primária própria; entidade fraca (ex.: `Dependente` ligada a `Servidor`) depende de uma entidade proprietária para ser identificada (relacionamento identificador).
- **Tipos de Atributos**: simples (atômico), composto (`endereco` → rua, número, CEP), **multivalorado** (`telefones` — gera nova tabela na passagem para o modelo relacional), derivado (`idade` calculada de `data_nascimento`).
- **Cardinalidades**: `1:1`, `1:N` (a chave estrangeira vai para o lado `N`), `N:N` (gera **tabela associativa** contendo as chaves estrangeiras de ambas as entidades).
- **Chaves**:
  - **Superchave**: qualquer conjunto de atributos que identifica unicamente uma tupla.
  - **Chave Candidata**: superchave **mínima** (sem atributos redundantes).
  - **Chave Primária (PK)**: chave candidata escolhida para identificar a tabela (`NOT NULL` + `UNIQUE`).
  - **Chave Alternativa**: chave candidata não escolhida como PK (implementada com `UNIQUE`).
  - **Chave Estrangeira (FK)**: referencia a PK (ou `UNIQUE`) de outra tabela garantindo **integridade referencial**.

### Formas Normais (Eliminação de Redundância e Anomalias)
A normalização previne anomalias de **inserção**, **atualização** e **exclusão**:

| Forma Normal | Pré-requisito | Regra Formal | Problema que Elimina |
| :---: | :---: | :--- | :--- |
| **1FN** | Relação válida | Todos os atributos devem ser **atômicos** (sem grupos repetitivos nem atributos multivalorados/compostos) | Colunas com listas (`"Python, SQL"`) ou `tel1, tel2, tel3` |
| **2FN** | Estar na 1FN | Todo atributo não chave depende **totalmente** da chave primária inteira (sem **dependência funcional parcial**) | Só pode ser violada se a PK for **composta**! |
| **3FN** | Estar na 2FN | Nenhum atributo não chave depende de outro atributo não chave (sem **dependência transitiva**: `PK -> A -> B`) | Ex.: `id_aluno -> cep -> cidade` na mesma tabela |
| **BCNF** *(Boyce-Codd)* | Estar na 3FN | Para toda dependência funcional não trivial `X -> Y`, **`X` deve ser uma superchave** | Casos raros com múltiplas chaves candidatas compostas sobrepostas |""",
                "fundatec_trap": "Regra de ouro para matar questões da FUNDATEC em segundos: uma tabela na 1FN cuja chave primária possui **um único atributo (PK simples)** já está **automaticamente na 2FN**, pois só pode existir dependência parcial quando a chave primária é **composta**! E atenção à 3FN vs BCNF: toda relação em BCNF está em 3FN, mas nem toda relação em 3FN está em BCNF.",
            },
            {
                "id": "ti-05-s2",
                "heading": "2. Linguagem SQL: Subconjuntos, JOINs, Agregações, Subconsultas e CTEs",
                "body_md": r"""### Subconjuntos da Linguagem SQL
- **DDL** (*Data Definition Language* — Linguagem de Definição de Dados): `CREATE`, `ALTER`, `DROP`, `TRUNCATE` (define/altera estrutura; `TRUNCATE` remove todas as linhas rapidamente sem disparar gatilhos por linha em muitos SGBDs).
- **DML** (*Data Manipulation Language* — Linguagem de Manipulação de Dados): `INSERT`, `UPDATE`, `DELETE` (e `SELECT`, frequentemente classificado à parte como **DQL** — Linguagem de Consulta de Dados).
- **DCL** (*Data Control Language* — Linguagem de Controle de Dados): `GRANT`, `REVOKE` (permissões de acesso).
- **TCL** (*Transaction Control Language* — Linguagem de Controle de Transações): `BEGIN`/`START TRANSACTION`, `COMMIT`, `ROLLBACK`, `SAVEPOINT`.

### Ordem Lógica de Execução de uma Consulta SQL
Embora escrevamos `SELECT` primeiro, o SGBD avalia a consulta nesta ordem:
1. **`FROM` / `JOIN`** (monta o conjunto base de tabelas)
2. **`WHERE`** (filtra **linhas individuais** antes do agrupamento — não aceita funções agregadas como `COUNT`/`SUM`)
3. **`GROUP BY`** (agrupa linhas com mesmos valores)
4. **`HAVING`** (filtra **grupos** resultantes do `GROUP BY` — aceita `COUNT()`, `AVG()`, `SUM()`)
5. **`SELECT`** (projeta colunas e cria apelidos/aliases)
6. **`DISTINCT`** (remove duplicatas)
7. **`ORDER BY`** (ordena o resultado final — já enxerga aliases do `SELECT`!)
8. **`LIMIT` / `OFFSET`** (pagina a saída)

### Tipos de JOIN e Consulta Aplicada
- **`INNER JOIN`**: retorna apenas registros com correspondência em ambas as tabelas.
- **`LEFT [OUTER] JOIN`**: retorna todos da tabela à esquerda + correspondentes da direita (ou `NULL` quando não houver par).
- **`RIGHT [OUTER] JOIN`**: inverso do `LEFT JOIN`.
- **`FULL [OUTER] JOIN`**: todos os registros de ambas as tabelas, preenchendo com `NULL` os lados sem correspondência.
- **`CROSS JOIN`**: produto cartesiano (`|A| × |B|` linhas).

```sql
-- Exemplo completo: departamentos com média salarial > 6000 e pelo menos 3 servidores ativos
SELECT
    d.nome AS departamento,
    COUNT(s.id) AS total_servidores,
    ROUND(AVG(s.salario), 2) AS media_salarial
FROM departamentos d
LEFT JOIN servidores s
       ON s.departamento_id = d.id
      AND s.ativo = TRUE
GROUP BY d.id, d.nome
HAVING COUNT(s.id) >= 3
   AND AVG(s.salario) > 6000.00
ORDER BY media_salarial DESC;
```

### Armadilhas do `NULL`, `IN` vs. `EXISTS` e CTEs (`WITH`)
- Em SQL (lógica ternária: `TRUE`, `FALSE`, `UNKNOWN`), `coluna = NULL` **sempre avalia para `UNKNOWN`** — use `IS NULL` / `IS NOT NULL`.
- `COUNT(*)` conta **todas** as linhas (incluindo nulos); `COUNT(coluna)` conta apenas linhas onde `coluna` **não é `NULL`**.
- `NOT IN (subconsulta)`: se a subconsulta retornar **qualquer `NULL`**, o predicado `NOT IN` retorna **vazio**! Prefira `NOT EXISTS`.
- **CTE (*Common Table Expression* — Expressão de Tabela Comum)**: consulta temporária nomeada criada com `WITH nome AS (SELECT ...) SELECT ... FROM nome`, que torna consultas complexas mais legíveis do que subconsultas aninhadas e permite consultas hierárquicas via `WITH RECURSIVE`.""",
                "fundatec_trap": "Quatro pegadinhas frequentes da FUNDATEC em SQL: (1) usar `AVG(salario) > 5000` dentro do `WHERE` (erro de sintaxe — agregações vão no `HAVING`); (2) colocar um filtro da tabela direita (`WHERE s.ativo = TRUE`) após um `LEFT JOIN`, o que descarta os `NULL`s e converte silenciosamente o `LEFT JOIN` em `INNER JOIN` (o filtro deve ir na cláusula `ON`); (3) confundir `COUNT(*)` com `COUNT(col)` quando há valores `NULL`; (4) classificar `GRANT`/`REVOKE` como DDL — são **DCL**!",
            },
            {
                "id": "ti-05-s3",
                "heading": "3. Índices (B-Tree/Hash), Planos de Execução (EXPLAIN), Transações ACID e Isolamento",
                "body_md": r"""### Índices e Análise de Desempenho (`EXPLAIN`)
Índices aceleram consultas (`SELECT`, `WHERE`, `JOIN`, `ORDER BY`) ao custo de espaço em disco e sobrecarga nas operações de escrita (`INSERT`, `UPDATE`, `DELETE`):
- **B-Tree** (padrão no PostgreSQL/MySQL): árvore balanceada ordenada. Suporta igualdade (`=`), **intervalos** (`<`, `<=`, `>`, `>=`, `BETWEEN`), `ORDER BY` e `LIKE 'prefixo%'` (mas **não** `LIKE '%sufixo'`).
- **Hash**: suporta **apenas igualdade exata (`=`)** em `O(1)` médio; não serve para intervalos nem ordenação.
- **Índice Composto `(a, b, c)`**: segue a **regra do prefixo à esquerda** — atende consultas filtrando por `(a)`, `(a, b)` ou `(a, b, c)`, mas em geral não acelera busca apenas por `(b)` ou `(c)`.
- **`EXPLAIN` vs. `EXPLAIN ANALYZE`**: `EXPLAIN` mostra o **plano estimado** pelo otimizador sem executar a consulta (*query*); `EXPLAIN ANALYZE` **executa realmente** a consulta (cuidado com `UPDATE`/`DELETE` — rode dentro de transação com `ROLLBACK`!) e exibe tempos e linhas reais (varredura sequencial `Seq Scan` vs. leitura por índice `Index Scan` vs. leitura exclusiva no índice `Index Only Scan`).

### Propriedades ACID das Transações
- **A — Atomicidade (*Atomicity*)**: tudo ou nada; se qualquer instrução falhar, o SGBD executa desfazimento (`ROLLBACK`) integral.
- **C — Consistência (*Consistency*)**: a transação leva o banco de um estado válido a outro estado válido (respeitando PKs, FKs, `CHECK`, `UNIQUE`, gatilhos/*triggers*).
- **I — Isolamento (*Isolation*)**: execuções concorrentes não devem interferir indevidamente umas nas outras.
- **D — Durabilidade (*Durability*)**: após a confirmação (`COMMIT`), os dados persistem mesmo em queda de energia ou falha de hardware (via **WAL** — *Write-Ahead Logging*, registro antecipado em disco).

### Fenômenos de Concorrência e Níveis de Isolamento (Padrão ANSI SQL)

| Nível de Isolamento | Dirty Read (Leitura Suja) | Non-Repeatable Read (Leitura Não Repetível) | Phantom Read (Leitura Fantasma) |
| :--- | :---: | :---: | :---: |
| **Read Uncommitted** *(Leitura Não Confirmada)* | Possível | Possível | Possível |
| **Read Committed** *(Leitura Confirmada — padrão PostgreSQL)* | Evitada | Possível | Possível |
| **Repeatable Read** *(Leitura Repetível — padrão MySQL InnoDB)* | Evitada | Evitada | Possível* |
| **Serializable** *(Serializável)* | Evitada | Evitada | Evitada |

*\*No padrão ANSI SQL, Repeatable Read ainda permite Leitura Fantasma (*Phantom Read*: novas linhas inseridas por outra transação que satisfazem o mesmo `WHERE`); implementações com controle de concorrência multiversão (**MVCC**) como o PostgreSQL já impedem fantasmas também nesse nível.*""",
                "fundatec_trap": "Distinção clássica cobrada pela FUNDATEC: **Leitura Suja (*Dirty Read*)** = ler dado ainda **não confirmado (*uncommitted*)** de outra transação; **Leitura Não Repetível (*Non-Repeatable Read*)** = ler a **mesma linha** duas vezes e ver valores alterados por um `UPDATE` já confirmado; **Leitura Fantasma (*Phantom Read*)** = reexecutar uma consulta por faixa (`WHERE`) e aparecerem **novas linhas** (ou sumirem linhas) por `INSERT`/`DELETE` confirmado de outra transação.",
            },
            {
                "id": "ti-05-s4",
                "heading": "4. ORMs em Python (SQLAlchemy e Django ORM) e o Problema N+1",
                "body_md": r"""Um **ORM** (*Object-Relational Mapper* — Mapeador Objeto-Relacional) mapeia tabelas relacionais para classes Python e linhas para instâncias, gerando SQL parametrizado (o que mitiga *SQL Injection* por padrão) e controlando migrações de esquema (Alembic no SQLAlchemy; `makemigrations`/`migrate` no Django).

### O Problema N+1 e Como Resolvê-lo
O **Problema N+1** ocorre quando a aplicação executa **1 consulta** para buscar `N` registros pais e, ao iterar sobre eles, o ORM dispara **mais `N` consultas adicionais** — carregamento preguiçoso / sob demanda (*lazy loading*) — para carregar um relacionamento de cada item, totalizando `N + 1` idas ao banco.

| Framework | Relacionamentos `ForeignKey` / `OneToOne` (para-um) | Relacionamentos `ManyToMany` / Reverse `FK` (para-muitos) |
| :--- | :--- | :--- |
| **Django ORM** | **`select_related("autor")`** — faz **1 SQL `JOIN`** no banco | **`prefetch_related("tags")`** — faz **2 consultas (*queries*)** (`IN (...)`) e associa em Python |
| **SQLAlchemy 2.0** | **`joinedload(Livro.autor)`** — faz `LEFT OUTER JOIN` | **`selectinload(Livro.tags)`** — faz segunda consulta com `WHERE id IN (...)` |

```python
# --- Django ORM: QuerySets são PREGUIÇOSOS (lazy) ---
# Só batem no banco ao iterar, fatiar com step, chamar list(), len(), count(), exists()
# ERRADO (N+1 queries):
for pedido in Pedido.objects.all():
    print(pedido.cliente.nome)  # dispara 1 SELECT por pedido!

# CORRETO (1 query com SQL JOIN):
for pedido in Pedido.objects.select_related("cliente").prefetch_related("itens"):
    print(pedido.cliente.nome, [i.sku for i in pedido.itens.all()])

# --- SQLAlchemy 2.0 (Core + ORM moderno com select()) ---
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

stmt = select(Pedido).options(joinedload(Pedido.cliente)).where(Pedido.ativo.is_(True))
# pedidos = session.scalars(stmt).all()
```""",
                "fundatec_trap": "A FUNDATEC adora inverter **`select_related`** e **`prefetch_related`** no Django ORM: lembre-se da regra mnemônica — **`select_related` = SQL `JOIN`** (use para relacionamentos simples de valor único / *single-valued*: `ForeignKey` e `OneToOneField`); **`prefetch_related` = consultas separadas + junção em Python** (use para coleções de múltiplos valores / *multi-valued*: `ManyToManyField` e relações reversas).",
            },
            {
                "id": "ti-05-s5",
                "heading": "5. Bancos NoSQL (4 Modelos) e Teorema CAP",
                "body_md": r"""Bancos **NoSQL** (*Not Only SQL* — "Não Apenas SQL") priorizam escalabilidade horizontal por particionamento em vários servidores (*sharding*), esquemas flexíveis e modelos de dados otimizados para padrões específicos de acesso, frequentemente adotando o modelo **BASE** (*Basically Available, Soft state, Eventual consistency* — Basicamente Disponível, Estado Flexível e Consistência Eventual) em contraste com ACID estrito.

### Os 4 Grandes Modelos NoSQL

| Modelo | Estrutura de Dados | Exemplos Famosos | Casos de Uso Ideais |
| :--- | :--- | :--- | :--- |
| **Chave-Valor** | Dicionário distribuído `chave -> valor` opaco | **Redis**, DynamoDB, Memcached | Cache de alta velocidade, sessões, controle de taxa (*rate limiting*), filas |
| **Orientado a Documentos** | Documentos semiestruturados (JSON/BSON) em coleções | **MongoDB**, CouchDB, Firestore | Catálogos de produtos, perfis heterogêneos, CMS, logs |
| **Colunar (Família de Colunas)** | Tabelas esparsas agrupadas por famílias de colunas | **Apache Cassandra**, HBase, ScyllaDB | Séries temporais, telemetria IoT, escrita massiva distribuída |
| **Orientado a Grafos** | Nós (vértices), arestas (relacionamentos) e propriedades | **Neo4j**, Amazon Neptune | Redes sociais, detecção de fraude, sistemas de recomendação |

### Teorema CAP (Eric Brewer)
Em um sistema de armazenamento **distribuído**, na presença de uma **Partição de Rede (P)** (inevitável em redes reais), é impossível garantir simultaneamente todas as três propriedades — é preciso escolher entre **Consistência (C)** ou **Disponibilidade (A)**:
- **C — Consistência (*Consistency*)**: toda leitura retorna a escrita mais recente ou um erro (todos os nós enxergam o mesmo dado no mesmo instante).
- **A — Disponibilidade (*Availability*)**: toda requisição recebida por um nó não falho recebe uma resposta (sem garantia de ser a escrita mais recente).
- **P — Tolerância a Particionamento (*Partition Tolerance*)**: o sistema continua operando mesmo quando mensagens entre nós são perdidas ou atrasadas pela rede.

> Como falhas de rede (**P**) sempre podem ocorrer em sistemas distribuídos, a escolha prática real é entre sistemas **CP** (priorizam consistência sob partição, podendo recusar escritas/leituras — ex.: MongoDB configurado com quorum, HBase, ZooKeeper) e **AP** (priorizam disponibilidade com **consistência eventual** — ex.: Cassandra, DynamoDB, CouchDB).""",
                "fundatec_trap": "Cuidado com a pegadinha clássica sobre o Teorema CAP: afirmar que a letra **C** do CAP significa o mesmo que a letra **C** de ACID! Não são idênticas: em ACID, Consistência refere-se à **integridade das regras/restrições do banco** (PK, FK, CHECK); no CAP, Consistência refere-se à **linearizabilidade/consistência entre réplicas distribuídas** (todos os nós retornam o dado mais recente). Outra pegadinha: dizer que é possível construir um sistema distribuído **CA** imune a falhas de rede.",
            },
        ],
        "quick_review": [
            "1FN = atributos atômicos; 2FN = sem dependência funcional parcial (só importa em PK composta); 3FN = sem dependência transitiva; BCNF = todo determinante é superchave.",
            "SQL: DDL (`CREATE`/`ALTER`/`DROP`/`TRUNCATE`), DML (`INSERT`/`UPDATE`/`DELETE`), DCL (`GRANT`/`REVOKE`), TCL (`COMMIT`/`ROLLBACK`).",
            "Ordem lógica SQL: `FROM/JOIN -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT`.",
            "`WHERE` filtra linhas (sem agregações); `HAVING` filtra grupos (aceita `COUNT`/`SUM`/`AVG`). Nunca compare com `= NULL`; use `IS NULL`.",
            "Índice B-Tree suporta igualdade, faixas (`>`, `BETWEEN`) e `ORDER BY`; Índice Hash suporta apenas igualdade exata (`=`).",
            "ACID: Atomicidade, Consistência, Isolamento, Durabilidade. Níveis ANSI: Read Uncommitted < Read Committed < Repeatable Read < Serializable.",
            "Problema N+1 no Django ORM: `select_related` usa SQL `JOIN` (FK/OneToOne); `prefetch_related` usa queries extras + junção em Python (M2M/reverse FK).",
            "NoSQL: Chave-Valor (Redis), Documentos (MongoDB), Colunar (Cassandra), Grafos (Neo4j). No Teorema CAP, sob partição (P), escolhe-se entre CP ou AP.",
        ],
    },

    # =========================================================================
    # MÓDULO TI-06 — ENGENHARIA DE SOFTWARE, UML, TESTES, GIT E ÁGIL
    # =========================================================================
    {
        "id": "ti-06",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 6,
        "title": "Engenharia de Software, UML, Testes (unittest/pytest), Git e Ágil",
        "subtitle": "Requisitos, diagramas UML 2.x, testes em Python e TDD, comandos Git avançados, Scrum 2020 e Kanban",
        "priority": "Alta",
        "estimated_minutes": 60,
        "edital_items": [
            "Engenharia de requisitos (funcionais, não funcionais e de domínio) e modelos de processo de software",
            "UML 2.x: Casos de Uso (include/extend), Classes (associação/agregação/composição), Sequência, Atividades, Estados, Componentes e Implantação",
            "Testes de software em Python (unittest, pytest, preparadores/fixtures, simuladores/mocks, parametrização e TDD)",
            "Controle de versão com Git (merge, rebase, reset, revert, cherry-pick e stash)",
            "Metodologias ágeis: Manifesto Ágil, Scrum (Guia 2020) e Kanban (WIP, Lead Time e Cycle Time)",
        ],
        "sections": [
            {
                "id": "ti-06-s1",
                "heading": "1. Engenharia de Requisitos e Modelos de Processo de Software",
                "body_md": r"""### Classificação de Requisitos (Sommerville / Pressman)
- **Requisitos Funcionais (RF)**: descrevem **o que** o sistema deve fazer — serviços, funcionalidades, entradas, processamentos e saídas (ex.: *"O sistema deve emitir comprovante de matrícula em PDF"*).
- **Requisitos Não Funcionais (RNF)**: definem **restrições e atributos de qualidade** sobre como o sistema opera — desempenho (*tempo de resposta < 200ms*), segurança (TLS 1.3, LGPD), disponibilidade (99,9%), usabilidade (WCAG AA), manutenibilidade e portabilidade.
- **Requisitos de Domínio**: derivam das regras de negócio ou legislação do setor de aplicação (ex.: fórmulas oficiais do IFFar ou normas do MEC), podendo gerar RFs ou RNFs.

### Modelos de Processo de Software
- **Cascata (*Waterfall*)**: fases sequenciais rígidas (Requisitos → Projeto → Implementação → Testes → Manutenção); inadequado quando requisitos mudam com frequência.
- **Incremental**: entrega o software em incrementos funcionais sucessivos (cada incremento adiciona valor utilizável).
- **Espiral (Barry Boehm)**: combina prototipação e abordagem iterativa com forte foco em **análise de riscos** a cada ciclo.
- **Ágil / Iterativo-Incremental**: ciclos curtos (sprints), feedback contínuo do cliente, entregas frequentes e adaptação a mudanças.""",
                "fundatec_trap": "A FUNDATEC costuma apresentar uma frase sobre tempo de resposta, criptografia ou compatibilidade com navegadores e perguntar se é Requisito Funcional: **NÃO**, é **Requisito Não Funcional (RNF)**! Outra pegadinha: confundir **Verificação** (*estamos construindo o produto certo da forma correta?* → conformidade com especificação) com **Validação** (*estamos construindo o produto certo?* → atende à necessidade real do usuário).",
            },
            {
                "id": "ti-06-s2",
                "heading": "2. Modelagem UML 2.x: Diagramas Estruturais e Comportamentais",
                "body_md": r"""A UML 2.x classifica seus diagramas em **Estruturais** (visão estática) e **Comportamentais** (visão dinâmica):

| Categoria | Diagrama | O que Modela |
| :--- | :--- | :--- |
| **Estrutural** | **Classes** | Classes, atributos, métodos, visibilidade (`+`, `-`, `#`, `~`), multiplicidades e relacionamentos |
| **Estrutural** | **Componentes** | Organização modular de software (bibliotecas, serviços, interfaces fornecidas/requeridas) |
| **Estrutural** | **Implantação (*Deployment*)** | Arquitetura física/hardware/nós (servidores, contêineres) e artefatos implantados neles |
| **Comportamental** | **Casos de Uso** | Funcionalidades sob a perspectiva dos **atores** externos (o *quê*, não o *como*) |
| **Comportamental** | **Sequência** | Troca de mensagens entre objetos ordenada **cronologicamente no tempo** (linhas de vida) |
| **Comportamental** | **Atividades** | Fluxo de trabalho/controle, decisões, bifurcações/junções paralelas (*forks/joins*) e raias (*swimlanes*) |
| **Comportamental** | **Máquina de Estados** | Ciclo de vida de **um único objeto**: estados, eventos/gatilhos e transições |

### Pegadinhas Cirúrgicas da UML 2.x
1. **Casos de Uso — `<<include>>` vs. `<<extend>>` (DIREÇÃO DA SETA TRACEJADA!)**:
   - **`<<include>>`** (obrigatório): o caso de uso **base aponta para o incluído** (`Base --<<include>>--> Incluído`). Ex.: `Emitir Nota` sempre inclui `Autenticar Usuário`.
   - **`<<extend>>`** (opcional/condicional): o caso de uso **estensor aponta para o base** (`Estensor --<<extend>>--> Base`). Ex.: `Aplicar Cupom` estende opcionalmente `Finalizar Compra`.
2. **Diagrama de Classes — Agregação vs. Composição**:
   - **Agregação (losango VAZIO/BRANCO no lado do todo)**: relação *todo-parte* **fraca**; a parte **sobrevive** sem o todo (ex.: `Turma ◇── Aluno`).
   - **Composição (losango PREENCHIDO/PRETO no lado do todo)**: relação *todo-parte* **forte** com dependência de ciclo de vida; destruído o todo, as partes são destruídas junto (ex.: `Pedido ◆── ItemPedido`).""",
                "fundatec_trap": "A direção da seta no `<<extend>>` é uma das questões mais derrubadoras da FUNDATEC! Decore: no **`<<include>>`**, a seta **sai** do caso de uso base para o incluído; no **`<<extend>>`**, a seta **aponta PARA o caso de uso base** (o opcional aponta para o principal). E no Diagrama de Classes, o losango (vazio na agregação, preto na composição) fica sempre encostado no lado do **TODO**, nunca da parte!",
            },
            {
                "id": "ti-06-s3",
                "heading": "3. Testes de Software em Python: unittest, pytest, Preparadores (Fixtures), Simuladores (Mocks) e TDD",
                "body_md": r"""### Técnicas, Níveis e Pirâmide de Testes
- **Caixa-Preta (Funcional)**: valida entradas e saídas conforme especificação, **sem conhecer o código interno** (particionamento de equivalência, análise de valor limite).
- **Caixa-Branca (Estrutural)**: examina a estrutura interna do código (cobertura de instruções, desvios/ramos e caminhos).
- **Níveis (da base ao topo da pirâmide)**: **Unitários** (rápidos, isolados, maior volume) → **Integração** (interação entre módulos/BD/APIs) → **Sistema / Ponta a Ponta (*E2E — End-to-End*)** (fluxo completo) → **Aceitação** (validação com negócio). **Teste de Regressão** garante que alterações novas não quebraram funcionalidades anteriores.

### `unittest` vs. `pytest`
- **`unittest`** (biblioteca padrão, inspirado no JUnit): exige herdar de `unittest.TestCase`, métodos `test_*`, asserções verbosas (`self.assertEqual`, `self.assertRaises`) e ganchos (*hooks*) de preparação e limpeza `setUp`/`tearDown`.
- **`pytest`** (padrão de mercado em Python): usa funções simples `test_*`, **`assert` nativo do Python** com introspecção detalhada, **preparadores reutilizáveis (*fixtures*)** injetáveis por parâmetro (escopos `function`, `class`, `module`, `package`, `session`), `@pytest.mark.parametrize` e plugins ricos (`pytest-cov`, `pytest-asyncio`).

```python
import pytest
from unittest.mock import MagicMock

@pytest.fixture
def repo_mock():
    repo = MagicMock()
    repo.buscar_taxa.return_value = 0.10
    return repo

@pytest.mark.parametrize("valor,esperado", [(100.0, 110.0), (200.0, 220.0), (0.0, 0.0)])
def test_calcular_total_com_taxa(repo_mock, valor: float, esperado: float) -> None:
    taxa = repo_mock.buscar_taxa("padrao")
    assert valor * (1 + taxa) == pytest.approx(esperado)
    repo_mock.buscar_taxa.assert_called_once_with("padrao")
```

### Ciclo TDD (*Test-Driven Development* — Desenvolvimento Guiado por Testes) e Dublês de Teste
- **TDD (Vermelho/*Red* → Verde/*Green* → Refatorar/*Refactor*)**: (1) **Vermelho (*Red*)**: escreve um teste automatizado que falha; (2) **Verde (*Green*)**: escreve o código mínimo para o teste passar; (3) **Refatorar (*Refactor*)**: melhora o design do código mantendo todos os testes verdes.
- **Dublês**: **Stub** (retorna respostas fixas pré-programadas), **Mock** (simulador que verifica interações/chamadas), **Fake** (implementação funcional simplificada, ex.: banco SQLite em memória), **Spy** (espião: envolve o objeto real registrando chamadas).""",
                "fundatec_trap": "Atenção ao `unittest.mock.patch`: deve-se aplicar a substituição (*patch*) **onde o objeto é USADO/IMPORTADO**, e não onde ele foi originalmente definido! Se `servico.py` fez `from api import buscar`, o patch correto é `@patch('servico.buscar')`, e não `@patch('api.buscar')`. Outra pegadinha: afirmar que 100% de cobertura de linhas garante ausência de bugs — FALSO!",
            },
            {
                "id": "ti-06-s4",
                "heading": "4. Controle de Versão com Git (Comandos e Fluxos)",
                "body_md": r"""O Git é um sistema de controle de versão **distribuído** que armazena o histórico como **fotografias completas do projeto (*snapshots*)** (identificadas por hashes SHA-1/SHA-256) e organiza o fluxo de trabalho em três áreas locais: **Diretório de Trabalho (*Working Directory*)** (arquivos editados) → **`git add`** → **Área de Preparação (*Staging Area / Index*)** → **`git commit`** → **Repositório Local (*Local Repository* — `.git`)**.

### Comandos Críticos e Diferenças Cobradas em Prova

| Comando | O que Faz | Reescreve Histórico? |
| :--- | :--- | :---: |
| `git fetch` | Baixa atualizações do remoto para referências locais **sem alterar** os arquivos de trabalho (*working tree*) | Não |
| `git pull` | Executa `git fetch` + `git merge` (ou `rebase` se configurado) na ramificação (*branch*) atual | Não* |
| `git merge` | Une ramificações (*branches*) via avanço direto (*fast-forward*) ou criando um **commit de fusão (*merge*)** (preserva bifurcação) | Não |
| `git rebase` | Reaplica commits de uma *branch* sobre outro commit base, gerando histórico **linear** | **Sim** (novos hashes) |
| `git reset --soft <ref>` | Move `HEAD`/*branch*; mantém Área de Preparação (*Staging Area*) e Diretório de Trabalho intactos | **Sim** |
| `git reset --mixed <ref>` | *(Padrão)* Move `HEAD`/*branch* e limpa Área de Preparação; preserva arquivos no Diretório de Trabalho | **Sim** |
| `git reset --hard <ref>` | Move `HEAD`/*branch* e **descarta** alterações da Área de Preparação e do Diretório de Trabalho | **Sim** (destrutivo) |
| `git revert <commit>` | Cria um **novo commit** que desfaz as mudanças de um commit antigo (seguro para ramificações públicas!) | **Não** |
| `git cherry-pick <hash>` | Copia/aplica um **commit específico** de outra *branch* para a *branch* atual | Não (cria novo commit) |
| `git stash` | Salva temporariamente modificações não confirmadas (*não commitadas*) numa pilha, limpando o *working tree* | Não |

```bash
# Fluxo seguro em branch compartilhada (ex.: main): usar REVERT, nunca reset/rebase!
git revert a1b2c3d

# Aplicar apenas um hotfix pontual de outra branch
git cherry-pick f9e8d7c

# Guardar trabalho em andamento para trocar de branch sem commitar
git stash push -m "wip: validacao cpf"
git switch hotfix/login
# ... depois voltar e restaurar:
git switch feature/cadastro && git stash pop
```""",
                "fundatec_trap": "A dupla mais cobrada em Git pela FUNDATEC: **`git reset` vs. `git revert`**! Em branches públicas/compartilhadas (`main`/`develop`), **NUNCA** use `git reset` ou `git rebase` em commits já enviados (`push`), pois reescrevem o histórico; use **`git revert`**, que gera um novo commit inverso preservando a integridade do histórico compartilhado. E lembre-se: o modo padrão de `git reset` sem flags é **`--mixed`**!",
            },
            {
                "id": "ti-06-s5",
                "heading": "5. Metodologias Ágeis: Manifesto Ágil, Scrum (Guia 2020) e Kanban",
                "body_md": r"""### Os 4 Valores do Manifesto Ágil (2001)
1. **Indivíduos e interações** mais que processos e ferramentas.
2. **Software em funcionamento** mais que documentação abrangente.
3. **Colaboração com o cliente** mais que negociação de contratos.
4. **Responder a mudanças** mais que seguir um plano.
*(Os itens à direita têm valor, mas valorizamos mais os da esquerda.)*

### Scrum (Guia Oficial 2020) — Estrutura 3–3–5
O **Time Scrum (*Scrum Team*)** é autogerenciável, multifuncional e sem hierarquias internas (geralmente até 10 pessoas), com **3 responsabilidades** (termo atualizado no Guia 2020):
1. **Dono do Produto (*Product Owner* — PO)**: maximiza o valor do produto e é o único responsável pelo gerenciamento da Lista de Pendências do Produto (*Product Backlog*).
2. **Scrum Master (SM)** *(facilitador/guardião do Scrum)*: responsável por estabelecer o Scrum conforme o guia, removendo impedimentos e servindo ao time e à organização (**não** é chefe nem gerente de projeto!).
3. **Desenvolvedores (*Developers*)**: criam qualquer aspecto de um Incremento utilizável a cada Sprint (substituiu "Development Team" em 2020).

**3 Artefatos e seus respectivos Compromissos (novidade central do Guia 2020!):**
- **Lista do Produto (*Product Backlog*)** → compromisso: **Meta do Produto (*Product Goal*)**.
- **Lista da Sprint (*Sprint Backlog*)** → compromisso: **Meta da Sprint (*Sprint Goal*)**.
- **Incremento** → compromisso: **Definição de Pronto (*Definition of Done — DoD*)**.

**5 Eventos (todos com duração máxima fixa / *timebox* definido):**
1. **Sprint** (contêiner dos demais eventos; duração fixa de **até 1 mês**).
2. **Planejamento da Sprint (*Sprint Planning*)** (máximo **8 horas** para Sprint de 1 mês).
3. **Reunião Diária (*Daily Scrum*)** (evento diário dos **Developers**, **15 minutos** fixos — foco no progresso rumo à Meta da Sprint).
4. **Revisão da Sprint (*Sprint Review*)** (máximo **4 horas** para Sprint de 1 mês — inspeciona o **Incremento** com partes interessadas/*stakeholders*).
5. **Retrospectiva da Sprint (*Sprint Retrospective*)** (máximo **3 horas** para Sprint de 1 mês — inspeciona **pessoas, processos e ferramentas** para melhoria contínua).

### Kanban (Fluxo Puxado)
Diferente do Scrum, o Kanban **não exige Sprints nem papéis fixos**: aplica-se sobre o fluxo existente com foco em:
- **Visualização do fluxo** em colunas no quadro.
- **Limitação do Trabalho em Progresso (WIP — *Work In Progress*)** para expor gargalos e evitar multitarefa excessiva.
- **Métricas essenciais**:
  - **Tempo Total de Entrega (*Lead Time*)**: tempo total desde o **pedido do cliente** (entrada no backlog) até a entrega final.
  - **Tempo de Ciclo (*Cycle Time*)**: tempo efetivo desde o **início do desenvolvimento** até a entrega (subconjunto do *Lead Time*).
  - **Vazão (*Throughput*)**: taxa de itens entregues por unidade de tempo.""",
                "fundatec_trap": "Pegadinhas atualizadas do Scrum Guide 2020 e Kanban: (1) a **Sprint Review** inspeciona o **produto/incremento**; a **Sprint Retrospective** inspeciona o **processo/time** — a banca vive invertendo as duas!; (2) somente o **Product Owner** tem autoridade para cancelar uma Sprint; (3) no Kanban, **Lead Time** começa na solicitação do cliente, enquanto **Cycle Time** começa apenas quando o time efetivamente puxa o item para trabalhar (logo, `Lead Time >= Cycle Time`).",
            },
        ],
        "quick_review": [
            "Requisito Funcional = O QUÊ o sistema faz; Requisito Não Funcional = COMO opera (desempenho, segurança, disponibilidade, usabilidade).",
            "UML Casos de Uso: `<<include>>` (obrigatório) seta sai do Base para Incluído; `<<extend>>` (opcional) seta sai do Estensor PARA o Base.",
            "UML Classes: Agregação = losango vazio (parte sobrevive ao todo); Composição = losango preto (ciclo de vida dependente). Losango sempre no TODO.",
            "Testes: Caixa-preta (especificação/sem ver código) vs Caixa-branca (estrutura interna); TDD = Vermelho (*Red*) → Verde (*Green*) → Refatorar (*Refactor*).",
            "`pytest` usa `assert` nativo, preparadores (*fixtures*) injetados por parâmetro e `@pytest.mark.parametrize`; `patch` deve mirar onde o objeto é **usado**.",
            "Git: `reset` (padrão `--mixed`) reescreve histórico local; `revert` cria novo commit desfazendo alterações (seguro em ramificações públicas); `rebase` lineariza reescrevendo hashes.",
            "Scrum 2020: 3 responsabilidades (PO, SM, Developers), 3 artefatos/compromissos (PB→Meta do Produto, SB→Meta da Sprint, Incremento→Definição de Pronto) e 5 eventos (Sprint ≤1 mês, Daily = 15 min).",
            "Kanban usa fluxo contínuo puxado com limites de **WIP** (trabalho em progresso); **Lead Time** (pedido→entrega) engloba o **Cycle Time** (início do trabalho→entrega).",
        ],
    },

    # =========================================================================
    # MÓDULO TI-07 — SEGURANÇA DE APLICAÇÕES, OWASP TOP 10 E LGPD
    # =========================================================================
    {
        "id": "ti-07",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 7,
        "title": "Segurança de Aplicações (JWT, OAuth2, RBAC, OWASP Top 10) e LGPD",
        "subtitle": "Autenticação (AuthN) vs Autorização (AuthZ), JWT, OAuth 2.0 + PKCE, RBAC, os 10 riscos do OWASP Top 10 com mitigação em Python e LGPD (Lei 13.709/2018)",
        "priority": "Alta",
        "estimated_minutes": 60,
        "edital_items": [
            "Autenticação (AuthN), Autorização (AuthZ), armazenamento seguro de senhas, JWT, OAuth 2.0 (+ PKCE) e RBAC",
            "OWASP Top 10 (A01 a A10): vulnerabilidades críticas e mitigação prática em Python, Django e FastAPI",
            "Proteções web essenciais: CSRF, XSS, SQL Injection, SSRF e cabeçalhos de segurança HTTP",
            "LGPD (Lei nº 13.709/2018) aplicada ao desenvolvimento de sistemas e Privacy by Design",
        ],
        "sections": [
            {
                "id": "ti-07-s1",
                "heading": "1. Autenticação, Autorização, JWT, OAuth 2.0 e RBAC",
                "body_md": r"""### AuthN vs. AuthZ e Armazenamento de Senhas
- **Autenticação (AuthN)**: verifica **quem** é o usuário (fatores: algo que sabe — senha; algo que possui — token/app MFA; algo que é — biometria).
- **Autorização (AuthZ)**: verifica **o que** o usuário autenticado pode fazer (ex.: **RBAC** — *Role-Based Access Control*, Controle de Acesso Baseado em Papéis, que atribui permissões a **papéis/perfis** e associa usuários aos papéis, facilitando governança e o **princípio do menor privilégio**).
- **Hashing de Senhas**: jamais armazene senhas em texto plano ou com hashes rápidos (MD5, SHA-1, SHA-256 puro). Utilize **funções lentas e resistentes a GPU com sal criptográfico (*salt*) único por senha**: **Argon2id** (recomendado pela OWASP), **bcrypt**, **scrypt** ou **PBKDF2**.

### JWT (*JSON Web Token* — RFC 7519)
Um JWT compacto assinado (JWS) possui **3 partes separadas por pontos** codificadas em **Base64URL**:
`Header.Payload.Signature`
- **Cabeçalho (*Header*)**: algoritmo (`HS256` simétrico com segredo compartilhado ou `RS256` assimétrico com chave privada/pública) e tipo (`JWT`).
- **Carga Útil / Dados (*Payload*)**: declarações (*claims*), como `sub` (sujeito/usuário), `iss` (emissor), `aud` (audiência), `iat` (emitido em) e **`exp`** (expiração — obrigatória!).
- **Assinatura (*Signature*)**: garante **integridade e autenticidade** (detecta adulteração do cabeçalho/dados), **NÃO confidencialidade!**

> **Regra crítica**: qualquer pessoa consegue decodificar Cabeçalho (*Header*) e Dados (*Payload*) de um JWT comum assinado (JWS) em Base64URL! **Nunca coloque senhas ou dados sensíveis no *payload*** (para sigilo/criptografia usa-se **JWE**). Sempre valide a assinatura no servidor fixando explicitamente os algoritmos aceitos (previne o ataque `alg: "none"` e confusão `RS256 -> HS256`).

### OAuth 2.0 (RFC 6749) e OpenID Connect (OIDC)
- **OAuth 2.0** é um framework de **delegação de autorização** (emite um token de acesso — *Access Token* — para acessar recursos sem compartilhar a senha do usuário). **OpenID Connect (OIDC)** é a camada de **autenticação** construída sobre o OAuth 2.0 (adiciona o token de identidade — **`ID Token`** — em formato JWT).
- **4 Papéis do OAuth 2.0**:
  1. **Proprietário do Recurso (*Resource Owner*)**: o usuário dono dos dados.
  2. **Cliente (*Client*)**: a aplicação que solicita acesso.
  3. **Servidor de Autorização (*Authorization Server*)**: autentica o usuário e emite os tokens.
  4. **Servidor de Recursos (*Resource Server*)**: a API que protege os recursos e valida o token de acesso (*Access Token*).
- **Fluxo Recomendado Atual**: **Código de Autorização + PKCE** (*Authorization Code + Proof Key for Code Exchange* — prova criptográfica com `code_verifier` e `code_challenge`), obrigatório para SPAs e apps mobile e recomendado até para clientes confidenciais (os fluxos *Implicit* e *ROPC* foram descontinuados no OAuth 2.1).""",
                "fundatec_trap": "Duas pegadinhas garantidas em Segurança: (1) afirmar que o payload do JWT é **criptografado** — FALSO! O JWT padrão (JWS) é apenas **codificado em Base64URL e assinado** (integridade ≠ sigilo); (2) afirmar que o OAuth 2.0 é um protocolo de **autenticação** — FALSO! OAuth 2.0 é de **autorização delegada**; quem adiciona autenticação padronizada sobre ele é o **OpenID Connect (OIDC)**.",
            },
            {
                "id": "ti-07-s2",
                "heading": "2. OWASP Top 10 (A01 a A05) com Mitigação Prática em Python",
                "body_md": r"""O **OWASP Top 10 (2021)** lista os riscos mais críticos de segurança em aplicações web e é presença obrigatória em provas para Desenvolvedor Python:

| Código | Risco OWASP | Exemplo de Falha | Mitigação Prática em Python / Web |
| :---: | :--- | :--- | :--- |
| **A01** | **Quebra de Controle de Acesso (*Broken Access Control*)** | **IDOR** (Referência Direta Insegura a Objeto: `/api/notas/105` sem checar se o usuário é dono); elevar perfil via campo extra no JSON | Checar autorização no **servidor** em toda rota (negar por padrão); filtrar consultas por `owner_id = current_user.id`; usar esquemas Pydantic fechados |
| **A02** | **Falhas Criptográficas (*Cryptographic Failures*)** | Tráfego HTTP sem TLS; senha em MD5/SHA-1; `SECRET_KEY` fixa no código (*hardcoded*) no Git | TLS 1.2+/1.3 + HSTS; Argon2id/bcrypt para senhas; segredos via variáveis de ambiente ou cofre (*Vault*) |
| **A03** | **Injeção (*Injection*)** | **SQL Injection** (`f"SELECT * FROM u WHERE id={x}"`), **XSS**, Injeção de Comandos (*Command Injection*: `os.system`, `shell=True`) | **Consultas parametrizadas (*Prepared Statements*)** ou ORM; escape automático (*auto-escape*) de templates (Django/Jinja2); `subprocess.run([...], shell=False)` |
| **A04** | **Design Inseguro (*Insecure Design*)** | Ausência de limite de tentativas de login ou fluxo de recuperação previsível | Modelagem de ameaças (*threat modeling*), controle de taxa (*rate limiting*), requisitos de segurança desde o projeto |
| **A05** | **Configuração Incorreta de Segurança (*Security Misconfiguration*)** | `DEBUG = True` em produção no Django (vaza pilhas de erro/*stack traces* e variáveis!), CORS `*` com credenciais, senhas padrão | `DEBUG = False`, `ALLOWED_HOSTS` restrito, cabeçalhos (*headers*) `CSP`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` |

```python
import sqlite3
import subprocess

# A03 - SQL Injection: NUNCA concatene strings!
def buscar_usuario_seguro(conn: sqlite3.Connection, email: str):
    # Query parametrizada: o banco separa estrutura SQL de dados
    return conn.execute("SELECT id, nome FROM usuarios WHERE email = ?", (email,)).fetchone()

# A03 - Command Injection: passe lista de argumentos e shell=False
def listar_diretorio_seguro(caminho: str) -> str:
    proc = subprocess.run(["ls", "-la", caminho], shell=False, capture_output=True, text=True, check=True)
    return proc.stdout
```""",
                "fundatec_trap": "Muita gente pensa que usar ORM torna o código 100% imune a SQL Injection — CUIDADO! Métodos como `Model.objects.raw(f'... {entrada}')`, `extra()` no Django ou `text(f'...')` no SQLAlchemy reintroduzem SQL Injection se não forem parametrizados. E lembre-se: no OWASP Top 10 (2021), **A01** passou a ser **Broken Access Control** (ultrapassando Injection, que foi para **A03**).",
            },
            {
                "id": "ti-07-s3",
                "heading": "3. OWASP Top 10 (A06 a A10), Desserialização Segura e CSRF",
                "body_md": r"""### Segunda Metade do OWASP Top 10 (2021)

| Código | Risco OWASP | Exemplo de Falha em Python | Mitigação Prática |
| :---: | :--- | :--- | :--- |
| **A06** | **Componentes Vulneráveis e Desatualizados (*Vulnerable and Outdated Components*)** | Bibliotecas desatualizadas com falhas públicas conhecidas (CVEs) no `requirements.txt` | Fixar versões, rodar `pip-audit` / Dependabot na esteira CI/CD, atualizar pacotes |
| **A07** | **Falhas de Identificação e Autenticação (*Identification and Authentication Failures*)** | Força bruta sem bloqueio, senhas fracas, ID de sessão na URL, sem rotação de sessão no login | Autenticação multifator (MFA), controle de taxa/bloqueio (*rate limiting/lockout*), cookies com `HttpOnly`, `Secure` e `SameSite`, expiração adequada |
| **A08** | **Falhas de Integridade de Software e Dados (*Software and Data Integrity Failures*)** | **`pickle.loads()`** ou **`yaml.load()`** em dados não confiáveis (permitem **Execução Remota de Código — RCE**!) | Usar **`json.loads()`** e **`yaml.safe_load()`**; verificar hashes/assinaturas de artefatos e esteiras CI/CD |
| **A09** | **Falhas de Registro e Monitoramento (*Security Logging and Monitoring Failures*)** | Não registrar falhas de login/acesso negado ou logar senhas/JWTs em texto claro | Logs estruturados de eventos críticos (sem segredos/dados sensíveis), alertas e retenção auditável |
| **A10** | **Falsificação de Requisição no Servidor — SSRF (*Server-Side Request Forgery*)** | Rota (*endpoint*) recebe uma `url` do usuário e faz `requests.get(url)`, permitindo acessar `http://169.254.169.254` (metadados de nuvem) ou rede interna | Lista explícita de permissões (*allowlist*) de domínios/esquemas, bloquear IPs privados/loopback/link-local, desabilitar redirecionamentos cegos |

### XSS vs. CSRF (Distinção Clássica de Prova)
- **XSS (*Cross-Site Scripting* — Injeção de Scripts entre Sites)**: explora a **confiança do usuário/navegador no site** para injetar e executar **JavaScript malicioso** no navegador da vítima (rouba tokens em `localStorage`, altera DOM). Mitigação: codificação de saída (*output encoding* / *auto-escaping*), sanitização de HTML, **CSP (*Content-Security-Policy* — Política de Segurança de Conteúdo)** e cookies **`HttpOnly`** (impede acesso via `document.cookie`).
- **CSRF (*Cross-Site Request Forgery* — Falsificação de Requisição entre Sites)**: explora a **confiança do servidor no navegador autenticado**, induzindo o navegador da vítima a enviar uma requisição autenticada (com cookie de sessão) sem o consentimento dela. Mitigação: **token anti-CSRF** imprevisível (`{% csrf_token %}` no Django) + cookie **`SameSite=Lax`** ou **`Strict`**.""",
                "fundatec_trap": "Três alvos certos da banca: (1) **`pickle` em Python NÃO é seguro** para dados de origem não confiável — `pickle.loads()` pode executar código arbitrário (A08); prefira JSON; (2) o atributo de cookie **`HttpOnly`** protege contra leitura via JS (XSS), **`Secure`** restringe envio a HTTPS e **`SameSite`** ajuda a mitigar **CSRF**; (3) **SSRF (A10)** faz o **servidor** disparar requisições a endereços internos/metadados escolhidos pelo atacante.",
            },
            {
                "id": "ti-07-s4",
                "heading": "4. LGPD (Lei nº 13.709/2018) Aplicada ao Desenvolvimento de Software",
                "body_md": r"""Como o IFFar é um órgão público federal que trata dados de estudantes, servidores e candidatos, a **LGPD** se aplica diretamente à arquitetura de software, bancos de dados e logs.

### Conceitos Essenciais (Art. 5º da LGPD)
- **Dado Pessoal**: informação relacionada a pessoa natural identificada ou identificável (nome, CPF, e-mail institucional, endereço IP, matrícula).
- **Dado Pessoal Sensível**: origem racial/étnica, convicção religiosa, opinião política, filiação sindical/religiosa/política, dado referente à **saúde** ou à **vida sexual**, dado **genético** ou **biométrico** (exige proteção reforçada e bases legais mais restritas — art. 11).
- **Dado Anonimizado**: dado relativo a titular que **não possa ser identificado**, considerando meios técnicos razoáveis e disponíveis na ocasião do tratamento. **Não é considerado dado pessoal** (salvo se o processo de anonimização puder ser revertido — diferente de **pseudonimização**, que continua sujeita à LGPD!).

### Agentes de Tratamento e Encarregado (DPO)
- **Controlador**: pessoa natural ou jurídica (ex.: o **IFFar**) a quem competem as **decisões** referentes ao tratamento de dados pessoais.
- **Operador**: realiza o tratamento **em nome do controlador** (ex.: empresa contratada que hospeda ou processa dados sob instrução).
- **Encarregado (DPO — *Data Protection Officer*)**: indicado pelo controlador e operador para atuar como **canal de comunicação** entre o controlador, os titulares dos dados e a **ANPD** (*Autoridade Nacional de Proteção de Dados*).

### Princípios e Requisitos Técnicos de Desenvolvimento (Privacidade desde a Concepção — *Privacy by Design*)
- **Finalidade, Adequação e Necessidade (Minimização)**: coletar apenas o **mínimo estritamente necessário** nos formulários e tabelas.
- **Bases Legais (Art. 7º)**: consentimento é apenas **uma** das 10 hipóteses; no setor público (IFFar), destacam-se **cumprimento de obrigação legal/regulatória** e **execução de políticas públicas** previstas em leis/regulamentos (art. 7º, II e III; art. 23).
- **Direitos do Titular (Art. 18)**: confirmação de tratamento, acesso, correção de dados incompletos/inexatos, anonimização/bloqueio/eliminação de dados excessivos, portabilidade, eliminação de dados tratados com consentimento e revogação do consentimento → exigem rotas (*endpoints*) e rotinas de exportação, exclusão segura e auditoria.
- **Segurança e Incidentes (Arts. 46 a 48)**: adotar medidas técnicas e administrativas desde a concepção (Segurança e Privacidade desde a Concepção — *Security & Privacy by Design*), criptografia em trânsito e repouso, controle de acesso (RBAC), logs sem vazamento de dados pessoais identificáveis (*PII*) e **comunicação à ANPD e ao titular** em caso de incidente que possa acarretar risco ou dano relevante.""",
                "fundatec_trap": "Duas pegadinhas certeiras da FUNDATEC sobre LGPD: (1) afirmar que **consentimento** é sempre obrigatório para tratar dados pessoais — FALSO! Existem 10 bases legais (art. 7º), como cumprimento de obrigação legal, execução de contrato e políticas públicas pela Administração; (2) confundir **pseudonimização** com **anonimização** — dados pseudonimizados (ex.: substituir CPF por hash reversível com chave mantida separadamente) **continuam sendo dados pessoais** sujeitos à LGPD!",
            },
        ],
        "quick_review": [
            "AuthN = quem você é; AuthZ = o que você pode fazer. RBAC associa permissões a papéis e usuários aos papéis (menor privilégio).",
            "Senhas devem ser armazenadas com **Argon2id**, **bcrypt** ou **PBKDF2** + salt único — nunca MD5/SHA-256 puro.",
            "JWT (JWS) = `Header.Payload.Signature` em Base64URL: garante **integridade/autenticidade**, NÃO confidencialidade (nunca ponha segredos no payload!).",
            "OAuth 2.0 é delegação de **autorização** (fluxo atual: **Authorization Code + PKCE**); **OpenID Connect (OIDC)** acrescenta autenticação (`ID Token`).",
            "OWASP Top 10 (2021): A01 Quebra de Controle de Acesso (*Broken Access Control* / IDOR), A02 Falhas Criptográficas, A03 Injeção (SQLi/XSS/Cmd), A05 Configuração Incorreta (`DEBUG=False`), A08 Integridade (`pickle` perigoso!), A10 SSRF.",
            "XSS executa JS malicioso no navegador (mitigue com escaping, CSP, cookie `HttpOnly`); CSRF forja requisição autenticada (mitigue com token anti-CSRF e `SameSite`).",
            "LGPD: Controlador decide; Operador trata em nome do controlador; Encarregado (DPO) é o canal com titulares e ANPD.",
            "LGPD: consentimento NÃO é a única base legal; dado **anonimizado** irreversível sai do escopo, mas dado **pseudonimizado** continua sendo dado pessoal.",
        ],
    },

    # =========================================================================
    # MÓDULO TI-08 — IMPLANTAÇÃO, LINUX, SHELL, WSGI/ASGI, NGINX, DOCKER E DEVOPS
    # =========================================================================
    {
        "id": "ti-08",
        "discipline": "ti",
        "discipline_label": "Conhecimentos Específicos (TI)",
        "order": 8,
        "title": "Implantação e DevOps: Linux, Shell Script, WSGI/ASGI, Nginx, Docker e CI/CD",
        "subtitle": "Administração Linux, Bash, Gunicorn/Uvicorn, proxy reverso Nginx, Dockerfile e docker-compose, pipelines CI/CD e observabilidade",
        "priority": "Média",
        "estimated_minutes": 55,
        "edital_items": [
            "Linux: permissões (chmod, chown), processos, serviços (systemd/systemctl) e logs (journalctl)",
            "Shell Script (Bash): shebang, variáveis, condicionais, laços, pipes, redirecionamentos e códigos de saída",
            "Servidores Python (WSGI/Gunicorn vs ASGI/Uvicorn) e Nginx (proxy reverso, balanceamento de carga e TLS)",
            "Docker (Dockerfile, CMD vs ENTRYPOINT, volumes, redes, multi-stage) e Docker Compose",
            "CI/CD (Integração, Entrega e Implantação Contínua) e Observabilidade (Logs, Métricas e Traces)",
        ],
        "sections": [
            {
                "id": "ti-08-s1",
                "heading": "1. Linux para Desenvolvedores: Permissões, Processos, systemd e Logs",
                "body_md": r"""### Permissões de Arquivos e Diretórios (`chmod` e `chown`)
No Linux, cada arquivo/diretório possui permissões para **Dono (`u`)**, **Grupo (`g`)** e **Outros (`o`)**, representadas em **octal** pela soma de **`r = 4`** (leitura), **`w = 2`** (escrita) e **`x = 1`** (execução / entrada em diretório):
- `chmod 755 script.sh` → `rwxr-xr-x` (dono: `7=4+2+1`; grupo: `5=4+1`; outros: `5=4+1`).
- `chmod 640 .env` → `rw-r-----` (dono lê/escreve; grupo lê; outros sem acesso).
- `chmod 600 chave.pem` → `rw-------` (exigido pelo SSH para chaves privadas).
- `chown -R www-data:www-data /var/www/app` → altera dono e grupo recursivamente.
- **Bits Especiais**: `SUID (4000)` executa com privilégio do dono; `SGID (2000)` herda grupo; **Bit Pegajoso (*Sticky Bit*, `1000`, ex.: `/tmp` com `1777`)** impede que um usuário apague arquivos de outros usuários no mesmo diretório.

### Processos, Sinais e Serviços com `systemd`
- **Inspeção**: `ps aux`, `top`/`htop`, `ss -tulpn` (portas TCP/UDP escutando e PIDs).
- **Sinais (`kill`)**:
  - **`SIGTERM` (15 — padrão do `kill <PID>`)**: solicita encerramento **gracioso** (a aplicação pode fechar conexões e salvar estado).
  - **`SIGKILL` (9 — `kill -9 <PID>`)**: força término imediato pelo kernel (não pode ser capturado nem ignorado).
  - **`SIGHUP` (1)**: tradicionalmente usado para recarregar configurações sem derrubar o serviço.
- **`systemd` (`systemctl` e `journalctl`)**:
  - `systemctl start|stop|restart|reload|status app.service`
  - `systemctl enable --now app.service` (habilita na inicialização/*boot* **e** inicia imediatamente)
  - `systemctl daemon-reload` (recarrega definições após editar arquivos `.service` em `/etc/systemd/system/`)
  - `journalctl -u app.service -f --since "1 hour ago"` (acompanha logs em tempo real do serviço).""",
                "fundatec_trap": "Pegadinha clássica de Linux: em um **diretório**, ter apenas permissão de leitura (`r`, `4`) permite listar nomes com `ls`, mas **NÃO permite entrar com `cd`** nem acessar arquivos internos — para atravessar um diretório é obrigatória a permissão de execução (**`x`, `1`**)! Outra pegadinha: `systemctl enable` sozinho **não inicia** o serviço imediatamente (apenas configura para o próximo boot, a menos que se use `--now`).",
            },
            {
                "id": "ti-08-s2",
                "heading": "2. Shell Script (Bash): Variáveis, Condicionais, Pipes e Redirecionamentos",
                "body_md": r"""### Boas Práticas e Sintaxe Essencial de Bash
- **Shebang** *(linha indicadora do interpretador)*: primeira linha `#!/usr/bin/env bash` indica qual programa executará o script.
- **Modo estrito recomendado**: `set -euo pipefail` (`-e` aborta em comando com erro; `-u` falha ao usar variável indefinida; `-o pipefail` propaga falha ocorrida em qualquer etapa de um encadeamento/*pipe*).
- **Sem espaços ao redor de `=`** na atribuição: `PORTA=8000` (escrever `PORTA = 8000` gera erro!).
- **Aspas**: aspas duplas `"$VAR"` expandem variáveis preservando espaços; aspas simples `'$VAR'` mantêm texto literal sem expansão.
- **Variáveis especiais**: `$0` (nome do script), `$1..$9` (argumentos posicionais), `$#` (quantidade de argumentos), `$@` (todos os argumentos preservando separação), **`$?`** (código de saída do último comando: **`0` = sucesso**, `!= 0` = erro).

### Descritores de Arquivo, Pipes e Redirecionamentos
- `0` = `stdin` (entrada padrão), `1` = `stdout` (saída padrão), `2` = `stderr` (saída de erro).
- `cmd > saida.txt` (sobrescreve stdout) | `cmd >> saida.txt` (anexa ao final).
- `cmd 2> erro.log` (redireciona apenas stderr).
- `cmd > tudo.log 2>&1` ou `cmd &> tudo.log` (redireciona stdout **e** stderr para o mesmo arquivo).
- `cmd1 | cmd2` (**duto/encadeamento — *pipe***): conecta o `stdout` de `cmd1` ao `stdin` de `cmd2`.
- `cmd1 && cmd2`: executa `cmd2` **somente se** `cmd1` retornar `0` (sucesso); `cmd1 || cmd2`: executa `cmd2` **somente se** `cmd1` falhar.

```bash
#!/usr/bin/env bash
set -euo pipefail

DESTINO="${1:-/var/backups/iffar}"
mkdir -p "$DESTINO"

if [[ -d "$DESTINO" ]]; then
    echo "Backup iniciado em $DESTINO"
    pg_dump iffar_db | gzip > "${DESTINO}/db_$(date +%F).sql.gz"
    echo "Concluído com código $?"
else
    echo "Diretório inválido" >&2
    exit 1
fi
```""",
                "fundatec_trap": "Atenção à ordem no redirecionamento `> arquivo.log 2>&1` vs `2>&1 > arquivo.log`: o Bash avalia da **esquerda para a direita**! Em `> arquivo.log 2>&1`, primeiro `stdout (1)` aponta para o arquivo e depois `stderr (2)` copia o destino de `1` (ambos vão para o arquivo). Se inverter (`2>&1 > arquivo.log`), `stderr` vai para o terminal e só `stdout` vai para o arquivo! Também lembre: no Bash, **`0` é sucesso (verdadeiro)** e diferente de zero é erro.",
            },
            {
                "id": "ti-08-s3",
                "heading": "3. Servidores Python (WSGI vs. ASGI) e Nginx como Proxy Reverso",
                "body_md": r"""### WSGI vs. ASGI: Por que Não Usar o Servidor de Desenvolvimento em Produção?
O servidor embutido de `manage.py runserver` ou `flask run` é voltado apenas a desenvolvimento local (sem endurecimento de segurança/*hardening*, concorrência robusta nem gestão de processos). Em produção, adota-se a arquitetura em camadas:
`Cliente (HTTPS) → Nginx (Proxy Reverso) → Gunicorn / Uvicorn (Servidor de Aplicação) → App Python`

| Característica | WSGI (PEP 3333) | ASGI |
| :--- | :--- | :--- |
| **Modelo de execução** | **Síncrono** (1 requisição bloqueia 1 trabalhador/*worker* ou *thread* até responder) | **Assíncrono** (`async`/`await`, não bloqueante com laço de eventos/*event loop*) |
| **Protocolos** | Apenas HTTP/1.x tradicional | HTTP/1.x, HTTP/2, **WebSockets**, eventos do servidor (SSE) e conexões longas (*long-polling*) |
| **Frameworks típicos** | Flask, Django tradicional | **FastAPI**, Starlette, Django Channels / Django async |
| **Servidores de produção** | **Gunicorn**, uWSGI, Waitress | **Uvicorn**, Hypercorn, Daphne |

> **Padrão de produção para FastAPI**: executar **Gunicorn** como gerenciador de múltiplos processos trabalhadores (*workers*) rodando a classe assíncrona do **Uvicorn** (`gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker --bind 127.0.0.1:8000`) — ou múltiplos *workers* do próprio Uvicorn/orquestrador de contêineres.

### Nginx como Proxy Reverso, Balanceador de Carga e Terminação TLS
O **Nginx** (arquitetura orientada a eventos/assíncrona) fica na borda recebendo tráfego da internet para:
1. **Terminação TLS/HTTPS** (certificados Let's Encrypt) e redirecionamento HTTP → HTTPS.
2. **Servir arquivos estáticos** (`/static`, `/media`) diretamente com altíssima performance e compressão `gzip`/`brotli`.
3. **Proxy Reverso (`proxy_pass`)** repassando cabeçalhos (*headers*) originais (`Host`, `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Proto`) ao app Python.
4. **Balanceamento de Carga (`upstream`)**: algoritmos de rodízio sequencial (*Round-Robin*, padrão), `least_conn` (menos conexões ativas) e `ip_hash` (afinidade por IP).

```nginx
upstream iffar_backend {
    least_conn;
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
}

server {
    listen 443 ssl http2;
    server_name api.iffar.edu.br;

    location /static/ {
        alias /var/www/iffar/static/;
    }

    location / {
        proxy_pass http://iffar_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```""",
                "fundatec_trap": "A banca gosta de confundir **Proxy Direto (Forward Proxy)** com **Proxy Reverso (Reverse Proxy)**: o proxy direto age em nome dos **clientes** (ex.: proxy corporativo filtrando acesso à internet); o **proxy reverso** (como o Nginx na frente do Gunicorn/Uvicorn) age em nome dos **servidores**, ocultando a topologia interna, fazendo TLS, cache e balanceamento. Também não confunda: FastAPI exige **ASGI** (não WSGI puro).",
            },
            {
                "id": "ti-08-s4",
                "heading": "4. Docker (Dockerfile, Volumes, Redes) e Docker Compose",
                "body_md": r"""### Contêiner vs. Máquina Virtual (VM)
- **VM**: virtualiza hardware completo via hipervisor (*Hypervisor*) e executa um **Sistema Operacional convidado (kernel próprio)** por VM (mais pesada, inicialização em minutos).
- **Contêiner (Docker)**: **compartilha o kernel do SO hospedeiro**, isolando processos, rede e sistema de arquivos com espaços de nomes (**Namespaces**) e limitando CPU/memória com grupos de controle (**cgroups**) do Linux (leve, inicialização em milissegundos).

### Instruções Críticas de `Dockerfile`
- **`FROM`**: imagem base (prefira versões enxutas como `python:3.12-slim` e construções em múltiplos estágios — **multi-stage builds** — para reduzir tamanho e superfície de ataque).
- **`WORKDIR`**: define diretório de trabalho dentro da imagem.
- **`COPY` vs. `ADD`**: prefira sempre **`COPY`** (copia arquivos locais de forma previsível); `ADD` possui comportamentos extras (descompactar `.tar` e baixar URLs) que reduzem transparência.
- **`RUN`**: executa comandos **no tempo de construção (*build*)** (cria uma nova camada da imagem — copie `requirements.txt` antes do código-fonte para aproveitar o **cache de camadas**!).
- **`CMD` vs. `ENTRYPOINT`** (campeão de prova!):
  - **`CMD`**: define o comando ou argumentos **padrão** ao iniciar o contêiner, sendo **facilmente sobrescrito** por argumentos passados no `docker run <imagem> <novo_cmd>`.
  - **`ENTRYPOINT`**: define o **executável fixo** do contêiner; argumentos passados no `docker run` são **anexados** ao `ENTRYPOINT` (e quando combinados, `CMD` fornece os argumentos padrão para o `ENTRYPOINT`).
- **`USER`**: alternar para usuário **não-root** por segurança.

### Persistência, Redes e Docker Compose
- O sistema de arquivos do contêiner é **efêmero** (camada gravável perdida ao remover o contêiner). Para persistir dados (ex.: PostgreSQL), usam-se **Volumes Nomeados** (gerenciados pelo Docker, padrão em produção) ou **Montagens Vinculadas (*Bind Mounts*)** (mapeiam pasta da máquina hospedeira/*host*, comuns em desenvolvimento). `tmpfs` fica apenas na RAM.
- **Redes Docker**: `bridge` (padrão isolada com DNS interno em redes customizadas), `host` (compartilha pilha de rede da máquina hospedeira), `none` (sem rede).
- **Docker Compose (`compose.yaml` / `docker-compose.yml`)**: orquestra múltiplos contêineres de uma aplicação localmente em um único arquivo declarativo (ex.: `api` + `db` + `redis`). Cria automaticamente uma rede interna onde cada serviço conversa pelo nome (ex.: `postgres://db:5432`), sobe tudo com `docker compose up -d` e respeita ordem de subida com `depends_on` (combinado com `healthcheck` para aguardar o banco ficar realmente pronto).

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser
EXPOSE 8000
ENTRYPOINT ["uvicorn", "app:app"]
CMD ["--host", "0.0.0.0", "--port", "8000"]
```""",
                "fundatec_trap": "A diferença entre **`RUN`** (executa na construção/**build** da imagem) e **`CMD`/`ENTRYPOINT`** (executam na execução/**runtime** ao iniciar o contêiner) é questão certa em provas DevOps! Igualmente importante: `EXPOSE 8000` no Dockerfile é apenas **documentação** da porta — ela só é publicada para a máquina hospedeira (*host*) quando se passa `-p 8000:8000` no `docker run` (ou `ports:` no `docker-compose.yml`).",
            },
            {
                "id": "ti-08-s5",
                "heading": "5. CI/CD, Estratégias de Implantação (Deploy) e Observabilidade",
                "body_md": r"""### Integração Contínua (CI) vs. Entrega Contínua (*Continuous Delivery*) vs. Implantação Contínua (*Continuous Deployment*)
- **Integração Contínua (CI)**: desenvolvedores integram código com frequência ao repositório principal, disparando esteiras (*pipelines*) automatizadas de padronização de código (**lint** com `ruff`), **análise estática/segurança** (`mypy`, `pip-audit`, SAST), **testes automatizados** (`pytest`) e **construção (*build*) de artefatos/imagens Docker**.
- **Entrega Contínua (*Continuous Delivery*)**: o software validado pela CI fica **sempre pronto para ir à produção** (geralmente implantado automaticamente em homologação/*staging*), exigindo **aprovação manual** para promover à produção.
- **Implantação Contínua (*Continuous Deployment*)**: toda mudança que passa em todas as etapas automatizadas da esteira é **implantada automaticamente em produção**, sem intervenção humana.

### Estratégias de Implantação com Baixo Risco
- **Atualização Gradual (*Rolling Update*)**: substitui instâncias antigas por novas gradualmente (sem indisponibilidade — *zero downtime* — e menor custo extra de infraestrutura).
- **Implantação Azul-Verde (*Blue-Green Deployment*)**: mantém dois ambientes completos idênticos (**Blue** em produção, **Green** com a nova versão); após validação, o balanceador vira o tráfego para o Green (permite **reversão instantânea / *rollback*** voltando para o Blue).
- **Liberação Canário (*Canary Release*)**: direciona inicialmente uma pequena fração do tráfego (ex.: 5%) para a nova versão, monitorando erros/latência antes de expandir para 100%.

### Os 3 Pilares da Observabilidade
1. **Logs**: registros discretos de eventos com carimbo de data/hora (*timestamp* — prefira **logs estruturados em JSON** com `request_id`/`correlation_id` enviados para `stdout`/`stderr` em contêineres, seguindo *The Twelve-Factor App*).
2. **Métricas**: séries temporais numéricas agregáveis (ex.: taxa de requisições, erros 5xx, latência p95/p99, uso de CPU/RAM — coletadas por **Prometheus** e visualizadas no **Grafana**).
3. **Traces (Rastreamento Distribuído)**: acompanham o ciclo de vida completo de uma requisição através de múltiplos serviços e consultas SQL (padrão aberto **OpenTelemetry** + Jaeger/Tempo).
- **Verificações de Saúde (*Health Checks*)**: **Sonda de Vitalidade (*Liveness Probe*)** verifica se o processo está vivo (se falhar, reinicia o contêiner); **Sonda de Prontidão (*Readiness Probe*)** verifica se o serviço está pronto para receber tráfego (ex.: conectado ao banco; se falhar, remove temporariamente do balanceador).""",
                "fundatec_trap": "A FUNDATEC costuma cobrar a diferença exata entre **Entrega Contínua (*Continuous Delivery*)** e **Implantação Contínua (*Continuous Deployment*)**: na **Entrega**, a publicação (*deploy*) em produção depende de um **gatilho/aprovação manual**; na **Implantação**, a publicação em produção é **totalmente automatizada**. Também não confunda **Sonda de Vitalidade (*Liveness*)** (reiniciar contêiner travado) com **Sonda de Prontidão (*Readiness*)** (tirar temporariamente do balanceador de carga sem necessariamente matar o processo).",
            },
        ],
        "quick_review": [
            "Linux octal: `r=4`, `w=2`, `x=1`. Para entrar em diretórios com `cd`, `x` é obrigatório. `SIGTERM (15)` encerra graciosamente; `SIGKILL (9)` força término imediato.",
            "`systemctl enable --now` ativa na inicialização (*boot*) e inicia agora; `journalctl -u servico -f` acompanha logs do `systemd`.",
            "Bash: `set -euo pipefail`, sem espaços no `=`, `$?` guarda código de saída (*exit code*: `0` = sucesso), `> arq 2>&1` redireciona stdout e stderr juntos.",
            "WSGI (Gunicorn/uWSGI) é síncrono (Flask/Django clássico); ASGI (Uvicorn/Hypercorn) é assíncrono e obrigatório para FastAPI e WebSockets.",
            "Nginx como Proxy Reverso faz terminação TLS, estáticos, compressão e balanceamento (`upstream`: rodízio/*Round-Robin*, `least_conn`, `ip_hash`).",
            "Contêineres compartilham o kernel do host (namespaces + cgroups); `RUN` executa na construção (*build*); `CMD` (sobrescrevível) e `ENTRYPOINT` (fixo) executam na execução (*runtime*); `EXPOSE` é apenas documentação.",
            "Entrega Contínua (*Continuous Delivery*) exige aprovação manual para produção; Implantação Contínua (*Continuous Deployment*) publica automaticamente; Azul-Verde (*Blue-Green*) oferece reversão (*rollback*) instantânea.",
            "3 Pilares da Observabilidade: **Logs** (eventos estruturados JSON), **Métricas** (séries temporais — Prometheus/Grafana) e **Traces** (rastreamento distribuído — OpenTelemetry).",
        ],
    },
]

