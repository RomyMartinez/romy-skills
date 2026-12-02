# Backend JavaScript: Fastify + TypeScript

## Por que Fastify

Rápido, com sistema de **plugins** (cada pedaço do app é encapsulado e registrado com `app.register`), schemas de rota nativos e logger (pino) embutido. Com `fastify-type-provider-zod`, o schema Zod da rota valida a entrada **e** tipa `req.body`/`req.params` automaticamente.

## Adicionar um recurso (checklist)

1. `src/domain/<recurso>.ts`: tipo da entidade + interface do repositório.
2. `src/schemas/<recurso>.schema.ts`: schemas Zod de entrada/saída.
3. `src/repositories/<recurso>.repository.ts`: implementação (memória → depois banco).
4. `src/services/<recurso>.service.ts`: regra de negócio; recebe o repositório no construtor.
5. `src/routes/v1/<recurso>.routes.ts`: rotas com `schema: { body, params, response }`.
6. Registrar em `src/routes/v1/index.ts` com `prefix: "/<recurso>"`.
7. Teste em `tests/` com `app.inject`.

Use `notes` (que vem no scaffold) como modelo e apague quando não precisar mais.

## Composição (injeção de dependência)

O scaffold faz `new NoteService(new InMemoryNoteRepository())` dentro do plugin de rotas: simples e suficiente no começo. Quando houver banco compartilhado, crie um plugin `plugins/db.ts` que faz `app.decorate("db", ...)` e monte os services a partir dele. Se o app crescer muito, considere um container leve (`awilix`).

## Próximos passos comuns

| Necessidade | Pacote | Nota |
|---|---|---|
| Banco SQL | **Drizzle ORM** (+ `drizzle-kit`) | Tipado, SQL-like, leve. Prisma é alternativa mais "mágica" |
| Auth | `@fastify/jwt` + `@fastify/cookie` | Plugin `plugins/auth.ts` com `preHandler` |
| Documentação | `@fastify/swagger` + `@fastify/swagger-ui` | Gera OpenAPI a partir dos schemas Zod |
| Rate limit | `@fastify/rate-limit` | |
| Segurança de headers | `@fastify/helmet` | |
| LLM | `langchain`, `@langchain/core`, `@langchain/openai` | Interface em `domain/`, adaptador em `src/ai/`, igual ao Python |
| Lint | ESLint + `typescript-eslint` ou Biome | |

## Pegadinhas

- **ESM + NodeNext:** imports relativos precisam de `.js` mesmo apontando para `.ts` (`import { x } from "./x.js"`). O TypeScript resolve.
- **`.env`:** carregado pelo próprio Node (`--env-file-if-exists=.env` nos scripts), sem pacote `dotenv`.
- **Erro em handler async:** basta `throw new AppError(...)`; o error handler central formata.
