# Contrato da API: o "design system" do backend

Assim como o design system visual garante que todo botão pareça da mesma família, o contrato garante que **toda resposta da API se comporte igual**. O frontend (e qualquer outro cliente) aprende as regras uma vez.

## Regras

| Aspecto | Regra |
|---|---|
| Versão | Prefixo `/api/v1`. Mudança que quebra cliente = `/api/v2` |
| Recursos | Substantivo no plural: `/tasks`, `/tasks/{id}`, `/tasks/{id}/comments` |
| Ações | Pelo método: `GET` lê, `POST` cria, `PATCH` altera parcialmente, `PUT` substitui, `DELETE` remove |
| Sucesso | Corpo = o recurso (ou lista). Sem envelope `data` |
| Listas grandes | `?limit=&cursor=` e resposta `{ "items": [...], "nextCursor": "..." }` |
| Erro | **Sempre** `{ "error": { "code", "message", "details" } }` |
| `code` | `snake_case` estável, para máquina: `not_found`, `validation_error`, `llm_not_configured` |
| `message` | Texto para humano, em português, pode mudar |
| `details` | Opcional: erros de campo, ids, contexto |
| Datas | ISO 8601 em UTC (`2026-10-02T20:00:00Z`) |
| Nomes no JSON | Python: `snake_case` · Node: `camelCase` (escolha um por projeto e não misture) |
| Health | `GET /api/v1/health` → `{ "status": "ok", "service", "version" }` |

## Status HTTP

| Código | Quando | `code` sugerido |
|---|---|---|
| 200 | leitura/alteração ok | |
| 201 | criado | |
| 204 | ok sem corpo (DELETE) | |
| 400 | regra de negócio violada | específico (`text_too_short`) |
| 401 / 403 | não autenticado / sem permissão | `unauthorized` / `forbidden` |
| 404 | não existe | `not_found` |
| 409 | conflito (duplicado) | `conflict` |
| 422 | entrada inválida | `validation_error` |
| 429 | rate limit | `rate_limited` |
| 500 | bug | `internal_error` (nunca vaze stack trace) |
| 503 | dependência fora (LLM, banco) | `service_unavailable` / `llm_not_configured` |

## Como o front consome

`frontend/src/lib/api-client.ts` lança `ApiError(status, code, message, details)`. Na UI, decida pelo `code` (estável) e mostre a `message`. Exemplo: `if (err.code === "llm_not_configured") mostrarAvisoDeConfiguracao()`.
