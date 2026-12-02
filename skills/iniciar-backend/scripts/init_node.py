#!/usr/bin/env python3
"""
Cria o backend JavaScript: Fastify + TypeScript, arquitetura em camadas
(routes → services → repositories/domain), validação com Zod, contrato de erro
padronizado (o mesmo do backend Python), testes com Vitest e CLAUDE.md.

Uso (a partir da raiz do projeto):
    python init_node.py [--dir backend] [--port 8000] [--frontend-url http://localhost:3000]

Requer: node >= 20.9 e pnpm. Funciona em Windows, macOS e Linux.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

DEPS = ["fastify", "@fastify/cors", "zod", "fastify-type-provider-zod"]
DEV_DEPS = ["typescript", "tsx", "@types/node", "vitest", "prettier"]


def log(msg: str) -> None:
    print(f"[backend] {msg}", flush=True)


def which_or_die(cmd: str) -> str:
    path = shutil.which(cmd)
    if not path:
        sys.exit(f"[backend] ERRO: '{cmd}' não encontrado no PATH. Instale antes de continuar.")
    return path


def run(args: list[str], cwd: Path) -> None:
    log("$ " + " ".join([Path(args[0]).stem, *args[1:]]))
    if subprocess.run(args, cwd=cwd).returncode != 0:
        sys.exit("[backend] ERRO: comando falhou.")


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.lstrip("\n"), encoding="utf-8")


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "app"


# ----------------------------------------------------------------------- templates
TSCONFIG = """
{
  "compilerOptions": {
    "target": "ES2023",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "rootDir": "src",
    "types": ["node"]
  },
  "include": ["src"]
}
"""

ENV_TS = """
import { z } from "zod";

/** Configuração validada no boot. Variável faltando = erro claro na hora de subir. */
const schema = z.object({
  NODE_ENV: z.enum(["development", "test", "production"]).default("development"),
  PORT: z.coerce.number().default(__PORT__),
  HOST: z.string().default("0.0.0.0"),
  CORS_ORIGINS: z
    .string()
    .default("__FRONTEND_URL__")
    .transform((s) => s.split(",").map((o) => o.trim())),
  APP_NAME: z.string().default("__PROJECT__"),
  APP_VERSION: z.string().default("0.1.0"),
});

export const env = schema.parse(process.env);
export type Env = typeof env;
"""

ERRORS_TS = """
/**
 * Contrato de erro da API. TODA resposta de erro tem o formato:
 *   { "error": { "code": "snake_case", "message": "...", "details": ... } }
 * Igual ao backend Python, e o frontend (ApiError) depende disso.
 */
export class AppError extends Error {
  constructor(
    message: string,
    public readonly statusCode = 400,
    public readonly code = "bad_request",
    public readonly details?: unknown,
  ) {
    super(message);
    this.name = "AppError";
  }
}

export class NotFoundError extends AppError {
  constructor(message = "Recurso não encontrado", details?: unknown) {
    super(message, 404, "not_found", details);
  }
}

export const errorBody = (code: string, message: string, details?: unknown) => ({
  error: { code, message, details: details ?? null },
});
"""

ERROR_HANDLER_TS = """
import type { FastifyInstance } from "fastify";
import { hasZodFastifySchemaValidationErrors } from "fastify-type-provider-zod";
import { AppError, errorBody } from "../core/errors.js";

/** Converte qualquer erro no envelope padrão. Registrado uma vez no app. */
export function registerErrorHandler(app: FastifyInstance) {
  app.setErrorHandler((err, req, reply) => {
    if (err instanceof AppError) {
      return reply.status(err.statusCode).send(errorBody(err.code, err.message, err.details));
    }
    if (hasZodFastifySchemaValidationErrors(err)) {
      return reply.status(422).send(errorBody("validation_error", "Dados inválidos", err.validation));
    }
    req.log.error(err);
    return reply.status(500).send(errorBody("internal_error", "Erro interno do servidor"));
  });

  app.setNotFoundHandler((req, reply) => {
    reply.status(404).send(errorBody("not_found", `Rota ${req.method} ${req.url} não existe`));
  });
}
"""

APP_TS = """
import cors from "@fastify/cors";
import Fastify from "fastify";
import {
  serializerCompiler,
  validatorCompiler,
  type ZodTypeProvider,
} from "fastify-type-provider-zod";
import { env } from "./config/env.js";
import { registerErrorHandler } from "./plugins/error-handler.js";
import { v1Routes } from "./routes/v1/index.js";

/**
 * Fábrica do app, separada do server.ts para os testes usarem app.inject()
 * sem abrir porta de rede.
 */
export async function buildApp() {
  const app = Fastify({
    logger: env.NODE_ENV === "test" ? false : { level: "info" },
  }).withTypeProvider<ZodTypeProvider>();

  // Zod valida entrada e serializa saída a partir dos schemas das rotas.
  app.setValidatorCompiler(validatorCompiler);
  app.setSerializerCompiler(serializerCompiler);

  await app.register(cors, { origin: env.CORS_ORIGINS, credentials: true });
  registerErrorHandler(app);
  await app.register(v1Routes, { prefix: "/api/v1" });

  return app;
}

export type App = Awaited<ReturnType<typeof buildApp>>;
"""

SERVER_TS = """
import { buildApp } from "./app.js";
import { env } from "./config/env.js";

const app = await buildApp();

try {
  await app.listen({ port: env.PORT, host: env.HOST });
} catch (err) {
  app.log.error(err);
  process.exit(1);
}

// Encerramento limpo (Ctrl+C, deploy): fecha conexões antes de sair.
for (const signal of ["SIGINT", "SIGTERM"] as const) {
  process.on(signal, () => void app.close().then(() => process.exit(0)));
}
"""

ROUTES_INDEX = """
import type { FastifyPluginAsync } from "fastify";
import { healthRoutes } from "./health.routes.js";
import { notesRoutes } from "./notes.routes.js";

/** Um arquivo de rotas por recurso, todos sob /api/v1. */
export const v1Routes: FastifyPluginAsync = async (app) => {
  await app.register(healthRoutes);
  await app.register(notesRoutes, { prefix: "/notes" });
};
"""

HEALTH_ROUTES = """
import type { FastifyPluginAsyncZod } from "fastify-type-provider-zod";
import { env } from "../../config/env.js";
import { healthResponse } from "../../schemas/health.schema.js";

export const healthRoutes: FastifyPluginAsyncZod = async (app) => {
  app.get("/health", { schema: { response: { 200: healthResponse } } }, async () => ({
    status: "ok" as const,
    service: env.APP_NAME,
    version: env.APP_VERSION,
  }));
};
"""

NOTES_ROUTES = """
/**
 * Controller de exemplo: só traduz HTTP <-> service. Sem regra de negócio aqui.
 * Apague esta feature quando criar as suas; ela existe para mostrar o fluxo.
 */
import type { FastifyPluginAsyncZod } from "fastify-type-provider-zod";
import { z } from "zod";
import { InMemoryNoteRepository } from "../../repositories/note.repository.js";
import { createNoteBody, noteSchema } from "../../schemas/note.schema.js";
import { NoteService } from "../../services/note.service.js";

export const notesRoutes: FastifyPluginAsyncZod = async (app) => {
  // Composição: aqui se escolhe a implementação concreta do repositório.
  const service = new NoteService(new InMemoryNoteRepository());

  app.get("/", { schema: { response: { 200: z.array(noteSchema) } } }, () => service.list());

  app.get(
    "/:id",
    { schema: { params: z.object({ id: z.string() }), response: { 200: noteSchema } } },
    (req) => service.get(req.params.id),
  );

  app.post(
    "/",
    { schema: { body: createNoteBody, response: { 201: noteSchema } } },
    async (req, reply) => reply.status(201).send(await service.create(req.body)),
  );
};
"""

HEALTH_SCHEMA = """
import { z } from "zod";

export const healthResponse = z.object({
  status: z.literal("ok"),
  service: z.string(),
  version: z.string(),
});
"""

NOTE_SCHEMA = """
import { z } from "zod";

/** DTOs da API: validação acontece na borda, antes de chegar ao service. */
export const noteSchema = z.object({
  id: z.string(),
  title: z.string(),
  createdAt: z.string(),
});

export const createNoteBody = z.object({
  title: z.string().trim().min(1).max(200),
});

export type CreateNoteInput = z.infer<typeof createNoteBody>;
"""

NOTE_ENTITY = """
/** Entidade do domínio: tipo puro, sem framework. */
export type Note = {
  id: string;
  title: string;
  createdAt: string;
};

/**
 * Porta (interface) do repositório. O service depende DESTE contrato, não de
 * um banco específico: Inversão de Dependência (o D do SOLID). Trocar memória
 * por Postgres = nova classe que implementa NoteRepository.
 */
export interface NoteRepository {
  findAll(): Promise<Note[]>;
  findById(id: string): Promise<Note | null>;
  save(note: Note): Promise<Note>;
}
"""

NOTE_REPO = """
import type { Note, NoteRepository } from "../domain/note.js";

/** Implementação em memória: boa para começar e para testes. */
export class InMemoryNoteRepository implements NoteRepository {
  private readonly notes = new Map<string, Note>();

  async findAll() {
    return [...this.notes.values()];
  }

  async findById(id: string) {
    return this.notes.get(id) ?? null;
  }

  async save(note: Note) {
    this.notes.set(note.id, note);
    return note;
  }
}
"""

NOTE_SERVICE = """
import { randomUUID } from "node:crypto";
import { NotFoundError } from "../core/errors.js";
import type { NoteRepository } from "../domain/note.js";
import type { CreateNoteInput } from "../schemas/note.schema.js";

/** Caso de uso / regra de negócio. Não conhece HTTP nem o banco concreto. */
export class NoteService {
  constructor(private readonly repo: NoteRepository) {}

  list() {
    return this.repo.findAll();
  }

  async get(id: string) {
    const note = await this.repo.findById(id);
    if (!note) throw new NotFoundError(`Nota ${id} não encontrada`);
    return note;
  }

  create(input: CreateNoteInput) {
    return this.repo.save({ id: randomUUID(), title: input.title, createdAt: new Date().toISOString() });
  }
}
"""

TEST_APP = """
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { buildApp, type App } from "../src/app.js";

let app: App;
beforeAll(async () => {
  app = await buildApp();
});
afterAll(() => app.close());

describe("API v1", () => {
  it("GET /health responde ok", async () => {
    const r = await app.inject({ method: "GET", url: "/api/v1/health" });
    expect(r.statusCode).toBe(200);
    expect(r.json().status).toBe("ok");
  });

  it("cria e busca uma nota", async () => {
    const created = await app.inject({ method: "POST", url: "/api/v1/notes", payload: { title: "Oi" } });
    expect(created.statusCode).toBe(201);
    const { id } = created.json();
    const found = await app.inject({ method: "GET", url: `/api/v1/notes/${id}` });
    expect(found.json().title).toBe("Oi");
  });

  it("validação usa o envelope de erro", async () => {
    const r = await app.inject({ method: "POST", url: "/api/v1/notes", payload: { title: "" } });
    expect(r.statusCode).toBe(422);
    expect(r.json().error.code).toBe("validation_error");
  });

  it("404 usa o envelope de erro", async () => {
    const r = await app.inject({ method: "GET", url: "/api/v1/notes/nao-existe" });
    expect(r.statusCode).toBe(404);
    expect(r.json().error.code).toBe("not_found");
  });
});
"""

VITEST_CONFIG = """
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: { include: ["tests/**/*.test.ts"], env: { NODE_ENV: "test" } },
});
"""

ENV_EXAMPLE = """
NODE_ENV=development
PORT=__PORT__
CORS_ORIGINS=__FRONTEND_URL__
"""

CLAUDE_MD = """
# Backend — __PROJECT__ (JavaScript)

Fastify + TypeScript (ESM) + Zod. Gerenciador: **pnpm**. Node >= 20.9.

## Comandos
- `pnpm dev` — dev com reload em http://localhost:__PORT__
- `pnpm test` · `pnpm typecheck` · `pnpm build` · `pnpm start` · `pnpm format`

## Arquitetura em camadas
```
src/
├── server.ts          # sobe o servidor (listen). Nada mais.
├── app.ts             # buildApp(): plugins, error handler, rotas. Usado pelos testes.
├── config/env.ts      # variáveis validadas com Zod
├── core/errors.ts     # AppError, NotFoundError, envelope de erro
├── plugins/           # plugins Fastify (error handler, auth, db…)
├── routes/v1/         # controllers: <recurso>.routes.ts. Finos.
├── schemas/           # schemas Zod = validação + tipos dos DTOs
├── services/          # regra de negócio / casos de uso
├── domain/            # entidades e interfaces (portas) dos repositórios
└── repositories/      # implementações concretas (memória, Postgres…)
tests/
```
Direção das dependências: `routes → services → domain ← repositories`.
- Rotas validam com o schema Zod e chamam o service. Sem regra de negócio na rota.
- Services recebem dependências pelo construtor (interfaces de `domain/`), nunca dão `new` em banco.
- Imports relativos terminam em `.js` (exigência do ESM/NodeNext, mesmo em arquivos .ts).
- Testes usam `buildApp()` + `app.inject()`, sem abrir porta.

## Contrato da API (design system do backend)
- Tudo sob `/api/v1`. Recursos no plural (`/notes`, `/notes/:id`).
- Sucesso: o próprio objeto validado pelo schema de resposta.
- Erro, SEMPRE: `{ "error": { "code": "snake_case", "message": "...", "details": ... } }`. Lance `AppError`/`NotFoundError`; o handler em `plugins/error-handler.ts` formata.
- JSON em `camelCase`. Arquivos `kebab-case` com sufixo de camada: `note.service.ts`, `note.routes.ts`, `note.schema.ts`.
- Status: 200, 201 criação, 204 sem corpo, 404, 422 validação, 500 inesperado.
- `src/routes/v1/notes.routes.ts` é um exemplo completo; apague ao criar suas features.

## IA (opcional)
Para LLM em JS, use LangChain.js (`pnpm add langchain @langchain/core @langchain/openai`). Siga o mesmo padrão: interface em `domain/`, adaptador em `ai/`, injetado no service.
"""


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".")
    p.add_argument("--dir", default="backend")
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--frontend-url", default="http://localhost:3000")
    a = p.parse_args()

    root = Path(a.root).resolve()
    project = root.name
    target = root / a.dir
    if target.exists() and any(target.iterdir()):
        sys.exit(f"[backend] ERRO: {target} já existe e não está vazia. Nada foi alterado.")
    pnpm = which_or_die("pnpm")
    which_or_die("node")

    sub = lambda s: (  # noqa: E731
        s.replace("__PROJECT__", project).replace("__PORT__", str(a.port))
        .replace("__FRONTEND_URL__", a.frontend_url)
    )
    pkg = {
        "name": f"{slug(project)}-backend",
        "version": "0.1.0",
        "private": True,
        "type": "module",
        "scripts": {
            "dev": "tsx watch --env-file-if-exists=.env src/server.ts",
            "build": "tsc",
            "start": "node --env-file-if-exists=.env dist/server.js",
            "typecheck": "tsc --noEmit",
            "test": "vitest run",
            "format": "prettier --write .",
        },
    }
    files = {
        "package.json": json.dumps(pkg, indent=2) + "\n",
        "tsconfig.json": TSCONFIG,
        "vitest.config.ts": VITEST_CONFIG,
        ".prettierrc": '{ "printWidth": 100 }\n',
        ".prettierignore": "pnpm-lock.yaml\ndist/\n",
        "src/config/env.ts": sub(ENV_TS),
        "src/core/errors.ts": ERRORS_TS,
        "src/plugins/error-handler.ts": ERROR_HANDLER_TS,
        "src/app.ts": APP_TS,
        "src/server.ts": SERVER_TS,
        "src/routes/v1/index.ts": ROUTES_INDEX,
        "src/routes/v1/health.routes.ts": HEALTH_ROUTES,
        "src/routes/v1/notes.routes.ts": NOTES_ROUTES,
        "src/schemas/health.schema.ts": HEALTH_SCHEMA,
        "src/schemas/note.schema.ts": NOTE_SCHEMA,
        "src/domain/note.ts": NOTE_ENTITY,
        "src/repositories/note.repository.ts": NOTE_REPO,
        "src/services/note.service.ts": NOTE_SERVICE,
        "tests/app.test.ts": TEST_APP,
        ".env.example": sub(ENV_EXAMPLE),
        ".env": sub(ENV_EXAMPLE),
        ".gitignore": "node_modules/\ndist/\n.env\n",
        "CLAUDE.md": sub(CLAUDE_MD),
    }
    for rel, content in files.items():
        write(target / rel, content)

    run([pnpm, "add", *DEPS], cwd=target)
    run([pnpm, "add", "-D", *DEV_DEPS], cwd=target)
    run([pnpm, "format"], cwd=target)
    run([pnpm, "typecheck"], cwd=target)
    run([pnpm, "test"], cwd=target)

    print(json.dumps({
        "component": "backend",
        "type": "node",
        "dir": a.dir,
        "port": a.port,
        "start": "pnpm dev",
        "health_url": f"http://localhost:{a.port}/api/v1/health",
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
