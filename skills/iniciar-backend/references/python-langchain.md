# Backend Python: FastAPI + LangChain/LangGraph

## Mapa de "onde vai cada coisa"

| Quero… | Onde | Observação |
|---|---|---|
| Novo endpoint | `api/v1/routes/<recurso>.py` + registrar em `api/v1/router.py` | Rota fina: valida (schema) e chama service |
| Formato de entrada/saída | `schemas/<recurso>.py` | Pydantic. Separe `XCreate`, `XUpdate`, `XResponse` |
| Regra de negócio | `services/<recurso>_service.py` | Recebe portas no construtor |
| Contrato com algo externo | `domain/ports.py` | `Protocol` com só os métodos que o service usa |
| Banco (SQLModel/SQLAlchemy) | `infrastructure/db/` (engine, sessão) e `infrastructure/repositories/` | O repositório implementa a porta |
| Prompt | `ai/prompts/<nome>.md` → `load_prompt("<nome>")` | |
| Chain (LCEL) | `ai/chains/<nome>.py` | `prompt | model | parser` |
| Agente / fluxo com estados | `ai/agents/<nome>.py` (LangGraph `StateGraph`) | |
| Ferramenta para agente | `ai/tools/<nome>.py` com `@tool` | Docstring vira a descrição para o LLM: capriche |
| RAG | `ai/retrievers/` (vector store, embeddings) | Ingestão de documentos em `scripts/` ou `services/` |
| Ligar implementação → service | `api/deps.py` | Único lugar que conhece as classes concretas |

## Exemplo: nova feature "resumir documento"

```python
# domain/ports.py
class SummarizerPort(Protocol):
    async def summarize(self, text: str) -> str: ...

# ai/chains/summarize.py — implementação com LangChain (LCEL)
class LangChainSummarizer:
    def __init__(self) -> None:
        prompt = ChatPromptTemplate.from_messages(
            [("system", load_prompt("summarize")), ("human", "{text}")]
        )
        self._chain = prompt | init_chat_model(settings.llm_model) | StrOutputParser()

    async def summarize(self, text: str) -> str:
        return await self._chain.ainvoke({"text": text})

# services/summary_service.py
class SummaryService:
    def __init__(self, summarizer: SummarizerPort) -> None:
        self._summarizer = summarizer

    async def summarize(self, text: str) -> str:
        if len(text) < 50:
            raise AppError("Texto curto demais para resumir", code="text_too_short")
        return await self._summarizer.summarize(text)

# api/deps.py
def get_summary_service() -> SummaryService:
    return SummaryService(LangChainSummarizer())

# api/v1/routes/summaries.py
@router.post("", response_model=SummaryResponse, status_code=201)
async def create(body: SummaryRequest, svc: Annotated[SummaryService, Depends(get_summary_service)]):
    return SummaryResponse(summary=await svc.summarize(body.text))
```
Teste do service com um `FakeSummarizer` (sem rede) + teste da rota com `app.dependency_overrides`.

## Agentes com LangGraph

- Estado tipado (`TypedDict` ou Pydantic) em `ai/agents/<nome>/state.py`; nós em `nodes.py`; montagem do grafo em `graph.py`.
- Compile o grafo uma vez (em `deps.py` com `@lru_cache` ou no `lifespan`) e reutilize. Compilar por requisição é lento.
- Memória de conversa: `checkpointer` (em memória para dev; Postgres em produção) com `thread_id` vindo do request.
- Streaming para o front: rota com `StreamingResponse` iterando `graph.astream(...)`, ou SSE. No Next, consuma com Vercel AI SDK ou `ReadableStream`.

## Próximos passos comuns

| Necessidade | Pacote | Nota |
|---|---|---|
| Banco | `sqlmodel` ou `sqlalchemy[asyncio]` + `asyncpg`, `alembic` | Migrações sempre com Alembic |
| Vetores (RAG) | `langchain-postgres` (pgvector) ou `langchain-chroma` | pgvector evita mais um serviço |
| Observabilidade de LLM | LangSmith ou Langfuse | Ver prompt, custo, latência por chamada |
| Auth | `pyjwt` + `passlib[bcrypt]` / ou provedor externo | Dependência `get_current_user` em `api/deps.py` |
| Rate limit | `slowapi` | Importante em endpoints de LLM (custo) |
| Outro provedor de LLM | `langchain-anthropic`, `langchain-google-genai`… | Só mudar `LLM_MODEL` no `.env` |

## Referência de produção

`github.com/wassim249/fastapi-langgraph-agent-production-ready-template`: mesmo espírito, com Alembic, pgvector, Langfuse, rate limiting e logs estruturados. Bom para consultar quando o projeto crescer, não para copiar inteiro no dia 1.
