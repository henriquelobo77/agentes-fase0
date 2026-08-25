# FASE 0 — Detalhamento dia a dia
## Python de engenharia através do loop cru · Semanas 1–8

**Objetivo de saída:** escrever, do zero e sem IA, um agente funcional em Python assíncrono com 3 tools, retry e tratamento de erro, em menos de 90 minutos.

---

## Setup único (faça antes da Semana 1 — ~2h)

| Item | O quê | Onde |
|---|---|---|
| Python 3.12+ | Instale via `uv` (gerenciador moderno, substitui pip/venv/pyenv) | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| Editor | VS Code + extensões Python, Pylance, Ruff | code.visualstudio.com |
| Git | Repositório `agentes-fase0` no GitHub, público | github.com |
| API key | Conta na Anthropic Console + chave + créditos iniciais | console.anthropic.com |
| Conta Academy | Cadastro no Anthropic Academy (13 cursos gratuitos, com certificado) | academy.claude.com |

**Estrutura do repositório** (crie agora, vai preencher ao longo das 8 semanas):

```
agentes-fase0/
├── semana01/
├── semana02/
├── ...
├── agente_final/
├── reps/            ← as reescritas sem IA ficam aqui
└── README.md        ← seu diário de bordo
```

O `README.md` é importante: uma linha por dia, o que fez e o que travou. É o que você vai olhar no check-out semanal — e é a matéria-prima do conteúdo que você vai publicar.

---

## Os recursos-âncora da fase (só estes cinco)

**1. CS50P — Introduction to Programming with Python (Harvard, gratuito)**
→ `cs50.harvard.edu/python`
A espinha dorsal das semanas 1–4. Escolhi este e não um curso de Python "para iniciantes" por um motivo específico: os *problem sets* são corrigidos automaticamente e não aceitam gambiarra. Você não consegue passar sem escrever o código. Para alguém que quer sair da dependência de IA, isso é exatamente o remédio.

**2. Real Python — asyncio walkthrough**
→ `realpython.com/async-io-python/`
Semanas 5–6. É a explicação mais clara que existe de event loop, corrotinas e `async`/`await`.

**3. Anthropic Academy**
→ `academy.claude.com` — comece por *Building with the Claude API*
Cursos oficiais, gratuitos, com certificado. Cobre autenticação, gestão de conversa, system prompts, tool calling e arquiteturas de agente.

**4. Repositório `anthropics/courses`**
→ `github.com/anthropics/courses`
Cinco cursos em notebooks, na ordem certa: API fundamentals → Prompt engineering interactive tutorial → Real world prompting → Prompt evaluations → Tool use. Os dois últimos são ouro puro para as Fases 1 e 2 — mas o *Tool use* você já usa aqui na Semana 7.

**5. Docs oficiais**
→ `platform.claude.com/docs` — Quickstart, Messages API, Tool Use
Não são para ler de ponta a ponta. São seu Cmd+F quando algo quebra.

---

## Ritmo diário padrão

| Dia | Tempo | Bloco |
|---|---|---|
| Seg–Sex | 1h30 | Estudo do dia + exercício |
| Sábado | 4h | Bloco de construção (o projeto da semana) |
| Domingo | — | Folga ou reposição |
| Distribuído | 1–2h | Publicar / ensinar |

**~13h/semana.** Se a semana render menos que 10h, não pule conteúdo — estique a semana. Fase 0 é fundação; ir rápido e mal aqui custa caro na Fase 3.

---

# SEMANA 1 — Fundamentos e a primeira chamada

**Meta:** parar de olhar código Python como texto e começar a ler como estrutura.

| Dia | O que fazer |
|---|---|
| **Seg** | CS50P Lecture 0 (Functions, Variables) — assista inteira, sem acelerar. Depois faça os exercícios `indoor`, `playback`, `faces`. |
| **Ter** | CS50P Lecture 1 (Conditionals). Problem set: `deep`, `bank`, `extensions`. |
| **Qua** | CS50P Lecture 2 (Loops). Problem set: `camel`, `coke`, `twttr`. |
| **Qui** | **REP SEM IA.** Escolha 3 scripts Python que o Claude já escreveu para você em algum projeto. Feche tudo. Reescreva do zero, olhando só as docs oficiais. Depois compare. Salve em `reps/semana01/`. |
| **Sex** | CS50P Lecture 3 (Exceptions) — `try`/`except`/`else`/`finally`, `raise`. Problem set: `fuel`, `taqueria`. |
| **Sáb** | **BLOCO DE CONSTRUÇÃO (4h):** primeira chamada à API da Anthropic em Python puro. Sem SDK wrapper de terceiros — use o SDK oficial `anthropic`. Faça: (1) uma chamada simples, (2) uma com system prompt, (3) uma com streaming, (4) uma que trata erro de rate limit. |

**Check-out da Semana 1 — responda por escrito no README:**
- Consigo explicar a diferença entre um parâmetro e um argumento?
- Consigo escrever um `try`/`except` que trata dois erros diferentes de formas diferentes, sem consultar nada?
- Minha chamada à API funciona e eu entendo cada linha dela?

---

# SEMANA 2 — Estruturas de dados e o loop de conversa

**Meta:** dominar dict e list de verdade — 80% do trabalho com agentes é manipular listas de mensagens.

| Dia | O que fazer |
|---|---|
| **Seg** | CS50P Lecture 4 (Libraries) — módulos, `import`, `random`, `sys`, `argparse`, pacotes de terceiros. Problem set: `emojize`, `figlet`. |
| **Ter** | Aprofundamento em listas e dicionários: comprehensions, `enumerate`, `zip`, `sorted` com `key`, dicts aninhados. Fonte: `docs.python.org/3/tutorial/datastructures.html`. Exercício: manipule um JSON aninhado de 3 níveis sem usar biblioteca nenhuma. |
| **Qua** | Type hints a sério: `list[str]`, `dict[str, Any]`, `Optional`, `Union`, `|`. Por que importa: seu schema de tool é literalmente um type hint. |
| **Qui** | **REP SEM IA.** Escreva do zero uma função que recebe uma lista de dicionários (mensagens: role + content), e retorna a lista truncada para caber num limite de N caracteres, preservando sempre a primeira e a última mensagem. Sem IA. Sem copiar. |
| **Sex** | Anthropic Academy — módulo de fundamentos da Claude API. Parâmetros do modelo, `max_tokens`, `temperature`, `stop_reason`. |
| **Sáb** | **BLOCO DE CONSTRUÇÃO:** um chat de linha de comando com memória. Mantém o histórico numa lista, imprime a resposta, aceita `/limpar` e `/sair`. Trate o caso do histórico ficar grande demais — usando a função que você escreveu na quinta. |

**Check-out:** consigo explicar, sem olhar, como a lista `messages` se transforma a cada turno de conversa?

---

# SEMANA 3 — Testes, arquivos e prompt engineering

**Meta:** começar a escrever código que se prova.

| Dia | O que fazer |
|---|---|
| **Seg** | CS50P Lecture 5 (Unit Tests) — `pytest`, `assert`, estrutura de teste. Problem set: `test_fuel`, `test_plates`. |
| **Ter** | CS50P Lecture 6 (File I/O) — ler/escrever arquivos, `with`, CSV, JSON. Problem set: `lines`, `pizza`, `scourgify`. |
| **Qua** | Escreva testes para o chat da Semana 2. Pelo menos 5 testes que passam e 2 que você espera que falhem. |
| **Qui** | **REP SEM IA.** Reescreva o chat inteiro da Semana 2 do zero, do arquivo em branco, sem olhar sua versão anterior. Cronometre. Anote o tempo. |
| **Sex** | Tutorial interativo de prompt engineering da Anthropic — capítulos 1 a 4 (`github.com/anthropics/prompt-eng-interactive-tutorial`). Rode os notebooks de verdade, não só leia. |
| **Sáb** | **BLOCO DE CONSTRUÇÃO:** capítulos 5 a 9 do tutorial + apêndice. Custa entre US$0,50 e US$2 em tokens. Ao final, salve num arquivo os 10 padrões de prompt que você quer reusar. |

**Check-out:** meu chat tem testes que rodam com `pytest` e passam? Quanto tempo levei para reescrevê-lo do zero?

---

# SEMANA 4 — OOP, Pydantic e organização de projeto

**Meta:** parar de escrever scripts e começar a escrever software.

| Dia | O que fazer |
|---|---|
| **Seg** | CS50P Lecture 8 (Object-Oriented Programming) — classes, `__init__`, atributos, métodos, propriedades. Problem set: `seasons`, `cookie`. |
| **Ter** | `dataclass` e quando usar em vez de classe comum. `docs.python.org/3/library/dataclasses.html`. |
| **Qua** | **Pydantic.** É a biblioteca que define schemas de tool. Modelos, validação, `model_json_schema()`. Fonte: `docs.pydantic.dev`. Exercício: modele um "pedido de cashback" com validação. |
| **Qui** | **REP SEM IA.** Refatore o chat para orientação a objetos: uma classe `Conversa` que gerencia histórico, uma classe `ClienteClaude` que encapsula a API. Do zero, sem IA. |
| **Sex** | CS50P Lecture 9 (Et Cetera) + estrutura de projeto Python: `pyproject.toml`, `src/`, imports relativos, `.env` com `python-dotenv`, `.gitignore`. |
| **Sáb** | **BLOCO DE CONSTRUÇÃO:** reorganize tudo que você fez até agora num pacote Python de verdade, instalável com `uv pip install -e .`, com testes rodando e README decente. Commit e push. |

**Check-out da Semana 4 — marco de meio de fase:**
- Consigo criar uma classe do zero com `__init__`, dois métodos e uma property, sem consultar nada?
- Meu repositório tem estrutura de projeto real, não uma pasta de scripts soltos?
- **Se a resposta a qualquer uma for não, pare e repita a semana.** Sem drama — é a fase inteira que depende disso.

---

# SEMANA 5 — asyncio, parte 1

**Meta:** entender o event loop de verdade. Esta é a semana mais difícil da fase.

| Dia | O que fazer |
|---|---|
| **Seg** | Real Python — *Python's asyncio: A Hands-On Walkthrough* (`realpython.com/async-io-python/`). Leia até a seção de `async`/`await`. Rode todos os exemplos. |
| **Ter** | Conceitos: corrotina, event loop, `asyncio.run()`, `await`. Escreva 5 corrotinas simples com `asyncio.sleep` e observe a ordem de execução. Se a ordem te surpreender, você entendeu o ponto. |
| **Qua** | `asyncio.gather()` — executar em paralelo. Exercício: faça 5 chamadas à API da Anthropic em paralelo e meça o tempo contra fazer as 5 em sequência. |
| **Qui** | **REP SEM IA.** Escreva do zero um script que baixa 10 URLs em paralelo com `httpx.AsyncClient`, com limite de 3 simultâneas via `asyncio.Semaphore`, e timeout de 5s por URL. |
| **Sex** | `asyncio.TaskGroup` (Python 3.11+) — a forma moderna, melhor que `gather` para tratamento de erro. E `asyncio.timeout`. |
| **Sáb** | **BLOCO DE CONSTRUÇÃO:** converta seu `ClienteClaude` para assíncrono. Use `AsyncAnthropic`. Faça o chat funcionar async. |

**Check-out:** consigo explicar, em voz alta, por que `await` não bloqueia o programa inteiro?

---

# SEMANA 6 — asyncio, parte 2 + resiliência

**Meta:** código async que não quebra quando a rede quebra.

| Dia | O que fazer |
|---|---|
| **Seg** | Tratamento de exceção em código async: exceções dentro de `gather` vs `TaskGroup`, `CancelledError`, cancelamento de tarefas. |
| **Ter** | **Retry com backoff exponencial.** Biblioteca `tenacity` — mas primeiro escreva um retry à mão, para entender. Depois use a biblioteca. |
| **Qua** | Rate limiting: `Semaphore` como limitador, e como tratar erro 429 da API respeitando o header `retry-after`. |
| **Qui** | **REP SEM IA.** Escreva um decorator `@retry_async(tentativas=3, backoff=2)` do zero. Sem `tenacity`, sem IA. Este é o exercício mais difícil da fase — reserve as 1h30 inteiras. |
| **Sex** | Logging estruturado: módulo `logging`, níveis, formatação, log em JSON. Por que importa: é o embrião da observabilidade da Fase 2. |
| **Sáb** | **BLOCO DE CONSTRUÇÃO:** deixe seu cliente async resiliente — retry, backoff, timeout, tratamento de 429, e log estruturado de cada chamada com tokens consumidos e latência. |

**Check-out:** se eu desligar o wi-fi no meio da execução, o que acontece? (A resposta certa não é "quebra".)

---

# SEMANA 7 — Tool use

**Meta:** o mecanismo central. Modelo pede ferramenta → você executa → devolve resultado → modelo continua.

| Dia | O que fazer |
|---|---|
| **Seg** | Docs oficiais de Tool Use (`platform.claude.com/docs`). Entenda o ciclo completo: `tool_use` block → você executa → `tool_result` block → próxima chamada. Preste atenção especial em `stop_reason`. |
| **Ter** | Curso *Tool use* do repositório `anthropics/courses`. Rode os notebooks. |
| **Qua** | Escreva 3 tools simples: uma calculadora, uma leitora de arquivo, uma consulta a uma API pública. Schema com Pydantic. |
| **Qui** | **REP SEM IA.** Escreva do zero o despachante de tools: recebe um `tool_use` block, encontra a função correspondente, valida os argumentos, executa, e formata o `tool_result` — inclusive quando a tool levanta exceção. |
| **Sex** | Tool use paralelo: quando o Claude pede várias tools no mesmo turno, execute-as em paralelo com `TaskGroup`. |
| **Sáb** | **BLOCO DE CONSTRUÇÃO:** o loop completo. Pergunta → Claude → tool → resultado → Claude → resposta final. Com limite máximo de iterações (importante: agente sem limite de loop é agente que queima seu crédito às 3 da manhã). |

**Check-out:** consigo desenhar o ciclo de tool use num papel, de memória, incluindo o que acontece quando a tool falha?

---

# SEMANA 8 — Montagem final e a prova

**Meta:** o entregável da fase, e o teste honesto.

| Dia | O que fazer |
|---|---|
| **Seg** | Projete o agente final no papel antes de codar. Que problema real ele resolve? Sugestão: algo pequeno da Nexen ou uma tarefa que você faz manualmente toda semana. Quais 3 tools? Que erros podem acontecer? |
| **Ter–Qua** | Construa. IA liberada nesses dois dias — você já provou que sabe fazer à mão. |
| **Qui** | Testes: pelo menos 8 testes com `pytest`, incluindo casos de falha de tool e de timeout. |
| **Sex** | Documente. README com: o que faz, arquitetura em texto, como rodar, quanto custa por execução. Escreva como se um cliente fosse ler — porque um dia vai. |
| **Sáb** | **A PROVA.** Arquivo em branco. Cronômetro. Sem IA, sem copiar do seu próprio código. Escreva um agente com loop, 3 tools, retry e tratamento de erro. **Meta: menos de 90 minutos.** |

**Se passar:** você tem a fundação. Fase 1 liberada.
**Se não passar:** identifique exatamente onde travou — foi async? foi o schema de tool? foi o despachante? — e faça uma semana 9 focada só nisso. Isso não é fracasso, é diagnóstico. E é literalmente o que você vai fazer com agentes na Fase 2.

---

## Conteúdo a publicar durante a fase

Um por semana, curto. Sugestões que já saem prontas do que você vai fazer:

| Semana | Tema |
|---|---|
| 1 | Por que decidi aprender Python de verdade depois de anos no n8n |
| 2 | Como a lista de mensagens de um chat realmente funciona por dentro |
| 3 | O que aprendi rodando o tutorial de prompt engineering da Anthropic |
| 4 | Scripts vs. software: a diferença que ninguém explica |
| 5 | asyncio explicado sem jargão |
| 6 | Seu agente vai falhar — a pergunta é como |
| 7 | O ciclo de tool use, desenhado |
| 8 | Construí um agente do zero em 90 minutos. Aqui está o código. |

A série inteira já é um mini-curso. E o repositório público é seu primeiro item de portfólio.

---

## Como usar o Claude durante a fase

**Pode:** revisar código que você já escreveu, explicar erro que você não entendeu, gerar exercícios extras, ser sabatinado ("me faça 10 perguntas sobre asyncio"), traduzir doc.

**Não pode (blocos de rep):** escrever o código antes de você, completar o que você começou, resolver o problem set.

**A regra dos 20 minutos:** travou por mais de 20 min num rep? Libere a IA — mas reescreva do zero no dia seguinte, sozinho.
