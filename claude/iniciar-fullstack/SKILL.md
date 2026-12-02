---
name: iniciar-fullstack
description: Inicia um projeto fullstack completo na pasta atual, já rodando. Faz git init, cria CLAUDE.md na raiz, monta frontend/ (Next.js) e backend/ (Python FastAPI + LangChain ou JavaScript Fastify), confere que os dois sobem e faz o primeiro commit. Orquestra as skills iniciar-frontend e iniciar-backend. Use sempre que a Romy pedir para iniciar, criar, começar, montar ou scaffoldar um projeto novo, app, sistema, SaaS ou TCC com front e back, mesmo que ela não diga "fullstack".
---

# Iniciar projeto fullstack

Orquestra duas skills irmãs e cuida do que é comum ao projeto todo (git, raiz, verificação, commit). Quem sabe montar o front e o back são elas; esta skill só define **ordem** e **parâmetros**. Assim cada parte evolui sozinha e pode ser usada isoladamente.

```
iniciar-fullstack  ─┬─ raiz: git, .gitignore, README, CLAUDE.md
                    ├─ iniciar-frontend → frontend/
                    ├─ iniciar-backend  → backend/
                    └─ healthcheck + primeiro commit
```

## Premissas

- A Romy **já está dentro da pasta do projeto**, e o nome da pasta é o nome do projeto. Não pergunte o nome e não crie subpasta com o nome.
- Ela usa o **Claude Code no PC** (provavelmente Windows). Os scripts são Python puro e funcionam em Windows/macOS/Linux; prefira chamá-los com `python` (no Windows, `py` também serve).
- Gerenciador JS: **pnpm**. Python: **uv**.

## Passo 0: dependências

Esta skill depende de `iniciar-frontend` e `iniciar-backend` instaladas. Para executar uma skill irmã, invoque-a pela ferramenta Skill. Se isso não for possível, leia o `SKILL.md` dela em `<pasta-das-skills>/<nome>/SKILL.md` (normalmente vizinha desta pasta) e siga. Se alguma não existir, diga qual falta e pare: não improvise o scaffold.

## Passo 1: uma pergunta só

Pergunte de uma vez (AskUserQuestion se disponível): **backend em Python + LangChain ou JavaScript (Fastify)?**

Não pergunte mais nada. Portas padrão: front 3000, back 8000. Antes de seguir, confira rapidamente:
- a pasta atual não tem `frontend/` nem `backend/` com arquivos (se tiver, pare e pergunte: os scripts nunca sobrescrevem);
- `git`, `node` (>= 20.9), `pnpm` e, se Python, `uv` estão no PATH. Se faltar algo, diga o que falta e como instalar, e pare.

## Passo 2: raiz

```
python <caminho-desta-skill>/scripts/init_root.py --backend <python|node>
```
Faz `git init -b main` (se ainda não for repo) e cria `.gitignore`, `.editorconfig`, `.gitattributes`, `README.md` e o **`CLAUDE.md` raiz**, sem sobrescrever arquivos existentes.

## Passo 3: frontend

Execute a skill **iniciar-frontend** com: raiz = pasta atual, `--port 3000`, `--api-url http://localhost:8000`. Ela não deve perguntar nada nem fazer commit/healthcheck: isso é desta skill. Guarde o JSON final que o script imprime.

## Passo 4: backend

Execute a skill **iniciar-backend** com: tipo = resposta do passo 1 (ela não pergunta de novo), `--port 8000`, `--frontend-url http://localhost:3000`. Sem commit/healthcheck. Guarde o JSON final.

Front e back são independentes: se o ambiente permitir, os dois podem rodar em paralelo para ganhar tempo.

## Passo 5: provar que está rodando

```
python <caminho-desta-skill>/scripts/healthcheck.py --backend <python|node>
```
Sobe os dois servidores, espera `http://localhost:3000` e `http://localhost:8000/api/v1/health` responderem 200 e encerra. Se falhar, ele mostra o motivo e as últimas linhas do log. Leia, corrija a causa (porta ocupada é o caso mais comum: veja quem usa a porta e pergunte antes de matar o processo) e rode de novo. Não declare sucesso sem este passo verde.

## Passo 6: primeiro commit

```
git add -A
git commit -m "chore: scaffold inicial (Next.js + <FastAPI|Fastify>)"
```
Antes, confira com `git status` que nenhum `.env` real entrou no stage (só `.env.example`).

## Passo 7: resposta final

Curta, em português:
1. A árvore de alto nível (raiz, `frontend/`, `backend/` e os três `CLAUDE.md`).
2. Os dois comandos para rodar (estão no `README.md`).
3. **Por que** a estrutura é assim, em 3 a 5 linhas: front por feature, back em camadas com portas (SOLID), contrato de erro único entre os dois, design system por tokens. A Romy quer aprender o padrão para reaplicar, não só usar.
4. Pendências reais, se houver: shadcn não instalado (rede), chave do LLM em `backend/.env` (Python).

## Os três CLAUDE.md

| Arquivo | Quem cria | Conteúdo |
|---|---|---|
| `CLAUDE.md` (raiz) | esta skill | mapa do projeto, comandos, regras globais (contrato da API, fronteira front/back, segredos, commits) |
| `frontend/CLAUDE.md` | iniciar-frontend | `@AGENTS.md` (regras da versão do Next) + arquitetura por feature + design system |
| `backend/CLAUDE.md` | iniciar-backend | camadas, portas/DI, contrato de erro, convenções |

O Claude Code carrega o da raiz sempre e o de cada subpasta quando trabalha nela. Por isso as regras específicas ficam nas subpastas e o da raiz fica enxuto.
