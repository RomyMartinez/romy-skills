---
name: iniciar-backend
description: Cria a pasta backend/ de um projeto, perguntando antes se será Python (FastAPI + LangChain/LangGraph, uv) ou JavaScript (Fastify + TypeScript, pnpm). Gera arquitetura em camadas com SOLID, contrato de erro padronizado da API, testes passando e CLAUDE.md próprio, já rodando. Use sempre que a Romy pedir para iniciar, criar, montar ou scaffoldar um backend, API, servidor ou back de um projeto, inclusive projetos de IA com LangChain, e quando a skill iniciar-fullstack mandar.
---

# Iniciar backend

Cria `backend/` dentro do projeto atual com uma base em camadas que separa HTTP, regra de negócio e infraestrutura (banco, LLM). Os dois sabores compartilham o **mesmo contrato de API**, então o frontend funciona igual com qualquer um.

A Romy quer **entender** as escolhas. Ao final, explique em poucas linhas o porquê das decisões principais (veja "O que explicar").

## 1. Pergunte o tipo primeiro

Se o tipo não veio da `iniciar-fullstack`, pergunte antes de qualquer coisa (use AskUserQuestion se disponível):

- **Python + LangChain**: FastAPI, LangChain/LangGraph, uv. Para projetos com IA/LLM.
- **JavaScript**: Fastify + TypeScript, pnpm. Para APIs sem foco em IA (LangChain.js pode entrar depois).

Não pergunte o nome do projeto: a Romy roda a skill de dentro da pasta do projeto, e o nome da pasta é o nome do projeto.

## Entradas

| Parâmetro | Padrão |
|---|---|
| tipo | perguntar (`python` ou `node`) |
| `--dir` | `backend` |
| `--port` | `8000` |
| `--frontend-url` | `http://localhost:3000` (origem liberada no CORS) |

## 2. Passos

1. **Pré-requisitos.** Python: `uv --version` (se faltar, mostre o instalador oficial em docs.astral.sh/uv e pare). Node: `node --version` (>= 20.9) e `pnpm --version`.
2. **Git.** Se a pasta atual não for repositório, rode `git init -b main`. Se já for (caso da fullstack), não mexa.
3. **Scaffold**, a partir da raiz do projeto:
   - Python: `python <caminho-desta-skill>/scripts/init_python.py --port 8000 --frontend-url http://localhost:3000`
   - Node: `python <caminho-desta-skill>/scripts/init_node.py --port 8000 --frontend-url http://localhost:3000`

   O script aborta sem alterar nada se `backend/` já tiver arquivos. Ele escreve a estrutura, instala dependências nas versões atuais, formata, roda lint/typecheck e testes. A última linha da saída é um JSON com `start`, `port` e `health_url` (a `iniciar-fullstack` usa isso).
4. **Rodar e conferir** (só quando usada sozinha): suba o comando `start` em segundo plano, confirme que `health_url` responde 200 e encerre o processo.
5. **Commit** (só quando usada sozinha): `git add backend && git commit -m "feat(backend): scaffold <FastAPI|Fastify>"`.
6. **Python:** lembre que `backend/.env` precisa da chave do provedor (`OPENAI_API_KEY` por padrão) para o `/api/v1/chat` funcionar. Sem ela o app sobe e o chat responde 503 `llm_not_configured`, de propósito.

## O que explicar no final

- **Camadas:** rota (HTTP) → service (regra) → porta/interface ← implementação (banco, LLM). Cada camada tem um motivo só para mudar (SRP).
- **Portas e injeção de dependência (o D do SOLID):** o service depende de `LLMPort`/`NoteRepository`, não do OpenAI ou do Postgres. Por isso os testes usam um fake sem rede, e trocar de provedor mexe num arquivo só.
- **Contrato de erro único:** `{ error: { code, message, details } }` em toda falha. O front trata erro num lugar só (`ApiError`).
- **Validação na borda:** Pydantic/Zod validam a entrada antes do service, que então trabalha com dados confiáveis.
- **Python:** prompts em `.md` (versionados e revisáveis); `init_chat_model("provedor:modelo")` troca de LLM pelo `.env`.

Para detalhes e para orientar os próximos passos da Romy:
- `references/python-langchain.md`: onde colocar chains, agentes LangGraph, tools, RAG, banco; exemplo de nova feature ponta a ponta.
- `references/node.md`: como adicionar recurso, banco (Drizzle/Prisma), auth e LangChain.js no Fastify.
- `references/contrato-api.md`: o "design system" do backend, com as regras completas do contrato.
