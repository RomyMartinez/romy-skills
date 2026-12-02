#!/usr/bin/env python3
"""
Cria o frontend Next.js (App Router + TS + Tailwind + shadcn/ui) com estrutura
por feature, já conectado ao backend via /api/v1/health.

Uso (a partir da raiz do projeto):
    python init_frontend.py [--dir frontend] [--port 3000] [--api-url http://localhost:8000]

Funciona em Windows, macOS e Linux. Requer: node >= 20.9 e pnpm.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

DEPS = [
    "@tanstack/react-query",
    "zod",
    "react-hook-form",
    "@hookform/resolvers",
    "zustand",
    "next-themes",
    "lucide-react",
    "clsx",
    "tailwind-merge",
]
DEV_DEPS = [
    "prettier",
    "prettier-plugin-tailwindcss",
    "vitest",
    "@vitejs/plugin-react",
    "jsdom",
    "@testing-library/react",
    "@testing-library/dom",
]
SHADCN_COMPONENTS = ["button", "input", "label", "card", "sonner"]


# --------------------------------------------------------------------------- utils
def log(msg: str) -> None:
    print(f"[frontend] {msg}", flush=True)


def which_or_die(cmd: str) -> str:
    path = shutil.which(cmd)
    if not path:
        sys.exit(f"[frontend] ERRO: '{cmd}' não encontrado no PATH. Instale antes de continuar.")
    return path


def run(args: list[str], cwd: Path, fatal: bool = True) -> bool:
    log("$ " + " ".join(Path(args[0]).stem if i == 0 else a for i, a in enumerate(args)))
    result = subprocess.run(args, cwd=cwd)
    if result.returncode != 0:
        if fatal:
            sys.exit(f"[frontend] ERRO: comando falhou (código {result.returncode}).")
        log("AVISO: comando falhou, seguindo adiante.")
        return False
    return True


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.lstrip("\n"), encoding="utf-8")


# ----------------------------------------------------------------------- templates
ENV_TS = """
import { z } from "zod";

/**
 * Variáveis de ambiente validadas na inicialização.
 * Se faltar alguma, o app quebra cedo com uma mensagem clara,
 * em vez de falhar silenciosamente no meio de uma requisição.
 * Só variáveis NEXT_PUBLIC_* chegam ao navegador.
 */
const schema = z.object({
  NEXT_PUBLIC_API_URL: z.string().url(),
});

export const env = schema.parse({
  NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL,
});
"""

API_CLIENT_TS = """
import { env } from "@/config/env";

/** Formato padrão de erro do backend: { error: { code, message, details } } */
export type ApiErrorBody = {
  error: { code: string; message: string; details?: unknown };
};

export class ApiError extends Error {
  constructor(
    public readonly status: number,
    public readonly code: string,
    message: string,
    public readonly details?: unknown,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

/**
 * Cliente HTTP único do app. Toda chamada ao backend passa por aqui,
 * então autenticação, headers e tratamento de erro ficam num só lugar.
 */
export async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${env.NEXT_PUBLIC_API_URL}${path}`, {
    ...init,
    headers: { "Content-Type": "application/json", ...init?.headers },
  });

  if (!res.ok) {
    const body = (await res.json().catch(() => null)) as ApiErrorBody | null;
    throw new ApiError(
      res.status,
      body?.error.code ?? "unknown_error",
      body?.error.message ?? res.statusText,
      body?.error.details,
    );
  }

  return (await res.json()) as T;
}
"""

API_CLIENT_TEST = """
import { afterEach, describe, expect, it, vi } from "vitest";

vi.mock("@/config/env", () => ({ env: { NEXT_PUBLIC_API_URL: "http://api.test" } }));

import { ApiError, apiFetch } from "./api-client";

afterEach(() => vi.restoreAllMocks());

describe("apiFetch", () => {
  it("retorna o JSON quando a resposta é ok", async () => {
    vi.spyOn(globalThis, "fetch").mockResolvedValue(
      new Response(JSON.stringify({ status: "ok" }), { status: 200 }),
    );
    await expect(apiFetch("/api/v1/health")).resolves.toEqual({ status: "ok" });
  });

  it("converte o envelope de erro do backend em ApiError", async () => {
    vi.spyOn(globalThis, "fetch").mockResolvedValue(
      new Response(JSON.stringify({ error: { code: "not_found", message: "Não encontrado" } }), {
        status: 404,
      }),
    );
    await expect(apiFetch("/x")).rejects.toMatchObject({
      name: "ApiError",
      status: 404,
      code: "not_found",
    } satisfies Partial<ApiError>);
  });
});
"""

UTILS_TS = """
import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

/** Junta classes do Tailwind resolvendo conflitos (ex.: "p-2 p-4" -> "p-4"). */
export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
"""

PROVIDERS_TSX = """
"use client";

import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { ThemeProvider } from "next-themes";
import { useState, type ReactNode } from "react";

/**
 * Providers globais. Fica num Client Component separado para que o
 * layout raiz continue sendo Server Component.
 */
export function AppProviders({ children }: { children: ReactNode }) {
  // useState garante um QueryClient por sessão do navegador (não compartilhado entre usuários no SSR).
  const [queryClient] = useState(
    () => new QueryClient({ defaultOptions: { queries: { staleTime: 60_000, retry: 1 } } }),
  );

  return (
    <QueryClientProvider client={queryClient}>
      <ThemeProvider attribute="class" defaultTheme="system" enableSystem disableTransitionOnChange>
        {children}
      </ThemeProvider>
    </QueryClientProvider>
  );
}
"""

LAYOUT_TSX = """
import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import { AppProviders } from "@/providers/app-providers";
import "./globals.css";

const geistSans = Geist({ variable: "--font-geist-sans", subsets: ["latin"] });
const geistMono = Geist_Mono({ variable: "--font-geist-mono", subsets: ["latin"] });

export const metadata: Metadata = {
  title: "__PROJECT__",
  description: "__PROJECT__",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="pt-BR" suppressHydrationWarning>
      <body className={`${geistSans.variable} ${geistMono.variable} antialiased`}>
        <AppProviders>{children}</AppProviders>
      </body>
    </html>
  );
}
"""

PAGE_TSX = """
import Link from "next/link";
import { ApiStatus } from "@/features/health/components/api-status";

export default function HomePage() {
  return (
    <main className="mx-auto flex min-h-dvh max-w-2xl flex-col justify-center gap-6 p-6">
      <h1 className="text-3xl font-semibold tracking-tight">__PROJECT__</h1>
      <p className="opacity-70">
        Frontend rodando. Edite <code>src/app/page.tsx</code> para começar.
      </p>
      <ApiStatus />
      <Link href="/design-system" className="underline underline-offset-4">
        Ver design system →
      </Link>
    </main>
  );
}
"""

HEALTH_TYPES = """
export type Health = { status: "ok"; service: string; version: string };
"""

HEALTH_API = """
import { apiFetch } from "@/lib/api-client";
import type { Health } from "../types";

/** Camada "api" da feature: só sabe COMO buscar o dado. */
export const getHealth = () => apiFetch<Health>("/api/v1/health");
"""

HEALTH_HOOK = """
"use client";

import { useQuery } from "@tanstack/react-query";
import { getHealth } from "../api/get-health";

/** Camada "hooks": conecta a chamada ao cache do TanStack Query. */
export function useHealth() {
  return useQuery({ queryKey: ["health"], queryFn: getHealth, refetchInterval: 10_000 });
}
"""

HEALTH_COMPONENT = """
"use client";

import { useHealth } from "../hooks/use-health";

/** Camada "components": só renderiza o estado que o hook entrega. */
export function ApiStatus() {
  const { data, isPending, isError } = useHealth();

  const label = isPending
    ? "Verificando backend…"
    : isError
      ? "Backend offline"
      : `Backend online · ${data.service} v${data.version}`;
  const color = isPending ? "bg-yellow-500" : isError ? "bg-red-500" : "bg-green-500";

  return (
    <div className="flex items-center gap-2 text-sm" role="status">
      <span className={`size-2.5 rounded-full ${color}`} aria-hidden />
      {label}
    </div>
  );
}
"""

DESIGN_SYSTEM_PAGE = """
/**
 * Vitrine do design system. Mostra os tokens (variáveis CSS do shadcn em
 * globals.css). Mude as cores lá e esta página reflete na hora.
 * Rota apenas para desenvolvimento: remova ou proteja antes de produção.
 */
const TOKENS = [
  "background", "foreground", "primary", "primary-foreground", "secondary",
  "secondary-foreground", "muted", "muted-foreground", "accent", "accent-foreground",
  "destructive", "border", "input", "ring", "card", "popover",
];

export default function DesignSystemPage() {
  return (
    <main className="mx-auto max-w-4xl space-y-10 p-6">
      <header>
        <h1 className="text-3xl font-semibold tracking-tight">Design system</h1>
        <p className="opacity-70">Tokens definidos em <code>src/app/globals.css</code>.</p>
      </header>

      <section className="space-y-3">
        <h2 className="text-xl font-medium">Cores</h2>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          {TOKENS.map((t) => (
            <div key={t} className="overflow-hidden rounded-lg border">
              <div className="h-14" style={{ background: `var(--${t})` }} />
              <code className="block p-2 text-xs">--{t}</code>
            </div>
          ))}
        </div>
      </section>

      <section className="space-y-3">
        <h2 className="text-xl font-medium">Tipografia</h2>
        <p className="text-4xl font-semibold tracking-tight">Título 4xl</p>
        <p className="text-2xl font-medium">Subtítulo 2xl</p>
        <p className="text-base">Texto base</p>
        <p className="text-sm opacity-70">Texto auxiliar sm</p>
        <p className="font-mono text-sm">Monoespaçada</p>
      </section>
    </main>
  );
}
"""

VITEST_CONFIG = """
import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

export default defineConfig({
  plugins: [react()],
  resolve: { tsconfigPaths: true }, // entende o alias "@/"
  test: { environment: "jsdom", include: ["src/**/*.test.{ts,tsx}"] },
});
"""

PRETTIERRC = """
{
  "semi": true,
  "singleQuote": false,
  "printWidth": 100,
  "plugins": ["prettier-plugin-tailwindcss"]
}
"""

CLAUDE_MD = """
@AGENTS.md

# Frontend — __PROJECT__

Next.js (App Router) + TypeScript + Tailwind CSS v4 + shadcn/ui. Gerenciador: **pnpm**.

## Comandos
- `pnpm dev` — servidor de desenvolvimento em http://localhost:__PORT__
- `pnpm lint` · `pnpm typecheck` · `pnpm test` · `pnpm format`
- `pnpm dlx shadcn@latest add <componente>` — adiciona componente de UI em `src/components/ui/`

## Arquitetura (por feature)
```
src/
├── app/             # SÓ rotas (page.tsx, layout.tsx, route groups). Pouca lógica aqui.
├── features/<nome>/ # tudo de uma funcionalidade
│   ├── api/         # funções que chamam o backend (usam lib/api-client)
│   ├── hooks/       # hooks TanStack Query / estado local da feature
│   ├── components/  # componentes da feature
│   ├── schemas/     # schemas Zod (forms e validação)
│   └── types.ts
├── components/ui/   # primitivos do shadcn (não colocar regra de negócio)
├── components/layout/ # header, sidebar, shell
├── lib/             # utilidades genéricas (api-client, cn)
├── hooks/           # hooks genéricos reutilizáveis
├── providers/       # providers globais (Query, Theme)
├── config/env.ts    # variáveis de ambiente validadas com Zod
└── types/           # tipos globais
```
Regras:
- Código usado por uma feature só fica DENTRO dela. Vai para `components/`, `lib/` ou `hooks/` só quando 2+ features usarem.
- Uma feature não importa de dentro de outra feature. Se precisar compartilhar, mova para a pasta compartilhada.
- Fluxo de dados: `component → hook (TanStack Query) → api/ → lib/api-client → backend`. Componente nunca chama `fetch` direto.
- Server Components por padrão. `"use client"` só onde há estado, efeitos ou eventos do navegador.
- Formulários: React Hook Form + `zodResolver` com o schema em `schemas/`.
- Estado global de UI (não de servidor): Zustand. Dado vindo do backend: sempre TanStack Query.

## Design system
- Tokens (cores, raio, fontes) são variáveis CSS em `src/app/globals.css`. Use as classes semânticas (`bg-primary`, `text-muted-foreground`, `border-border`), nunca cores fixas como `bg-blue-500` em componentes de produto.
- Componentes base vêm do shadcn em `src/components/ui/`. Customize lá, para o app inteiro mudar junto.
- Tema claro/escuro via `next-themes` (classe `.dark`).
- Vitrine dos tokens: http://localhost:__PORT__/design-system

## Backend
- URL em `NEXT_PUBLIC_API_URL` (`.env.local`). Contrato de erro: `{ "error": { "code", "message", "details" } }`, tratado por `ApiError` em `lib/api-client.ts`.

## Convenções
- Arquivos em `kebab-case` (`user-card.tsx`); componentes em `PascalCase`; hooks começam com `use`.
- Imports absolutos com `@/`.
- Testes ao lado do arquivo: `algo.test.ts`.
"""


# ------------------------------------------------------------------------- passos
def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".", help="raiz do projeto (padrão: pasta atual)")
    p.add_argument("--dir", default="frontend", help="nome da pasta do frontend")
    p.add_argument("--port", type=int, default=3000)
    p.add_argument("--api-url", default="http://localhost:8000")
    p.add_argument("--skip-shadcn", action="store_true", help="não roda o shadcn (útil offline)")
    a = p.parse_args()

    root = Path(a.root).resolve()
    project = root.name
    target = root / a.dir
    if target.exists() and any(target.iterdir()):
        sys.exit(f"[frontend] ERRO: {target} já existe e não está vazia. Nada foi alterado.")

    pnpm = which_or_die("pnpm")
    which_or_die("node")

    # 1. Scaffold oficial. --disable-git porque o git é controlado na raiz do projeto.
    run([pnpm, "create", "next-app@latest", a.dir, "--ts", "--tailwind", "--eslint", "--app",
         "--src-dir", "--import-alias", "@/*", "--use-pnpm", "--turbopack", "--disable-git",
         "--yes"], cwd=root)

    # 2. Bibliotecas do núcleo.
    run([pnpm, "add", *DEPS], cwd=target)
    run([pnpm, "add", "-D", *DEV_DEPS], cwd=target)

    # 3. shadcn/ui: não fatal. Sem internet para ui.shadcn.com o projeto ainda roda.
    shadcn_ok = False
    if not a.skip_shadcn:
        shadcn_ok = run([pnpm, "dlx", "shadcn@latest", "init", "-y", "-d"], cwd=target, fatal=False)
        if shadcn_ok:
            shadcn_ok = run([pnpm, "dlx", "shadcn@latest", "add", "-y", *SHADCN_COMPONENTS],
                            cwd=target, fatal=False)

    # 4. Estrutura por feature + arquivos base.
    src = target / "src"
    sub = lambda s: s.replace("__PROJECT__", project).replace("__PORT__", str(a.port))  # noqa: E731
    files = {
        "config/env.ts": ENV_TS,
        "lib/api-client.ts": API_CLIENT_TS,
        "lib/api-client.test.ts": API_CLIENT_TEST,
        "providers/app-providers.tsx": PROVIDERS_TSX,
        "app/layout.tsx": sub(LAYOUT_TSX),
        "app/page.tsx": sub(PAGE_TSX),
        "app/(dev)/design-system/page.tsx": DESIGN_SYSTEM_PAGE,
        "features/health/types.ts": HEALTH_TYPES,
        "features/health/api/get-health.ts": HEALTH_API,
        "features/health/hooks/use-health.ts": HEALTH_HOOK,
        "features/health/components/api-status.tsx": HEALTH_COMPONENT,
    }
    if not (src / "lib" / "utils.ts").exists():  # o shadcn cria este arquivo; se falhou, criamos.
        files["lib/utils.ts"] = UTILS_TS
    for rel, content in files.items():
        write(src / rel, content)
    for folder in ["components/ui", "components/layout", "hooks", "types"]:
        d = src / folder
        d.mkdir(parents=True, exist_ok=True)
        if not any(d.iterdir()):
            (d / ".gitkeep").touch()

    write(target / "vitest.config.mts", VITEST_CONFIG)
    write(target / ".prettierrc", PRETTIERRC)
    write(target / ".env.example", f"NEXT_PUBLIC_API_URL={a.api_url}\n")
    write(target / ".env.local", f"NEXT_PUBLIC_API_URL={a.api_url}\n")
    write(target / "CLAUDE.md", sub(CLAUDE_MD))

    # O .gitignore do create-next-app ignora ".env*", o que esconderia o .env.example.
    gi = target / ".gitignore"
    if gi.exists() and "!.env.example" not in gi.read_text(encoding="utf-8"):
        with gi.open("a", encoding="utf-8") as f:
            f.write("\n# exemplo de variáveis é versionado (sem segredos)\n!.env.example\n")

    # 5. Scripts extras no package.json (porta fixa no dev para casar com o healthcheck).
    pkg_path = target / "package.json"
    pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
    pkg["scripts"].update({
        "dev": f"next dev --port {a.port}",
        "typecheck": "tsc --noEmit",
        "test": "vitest run",
        "format": "prettier --write .",
    })
    pkg_path.write_text(json.dumps(pkg, indent=2) + "\n", encoding="utf-8")

    # 6. Verificação rápida: tipos e testes precisam passar.
    run([pnpm, "typecheck"], cwd=target)
    run([pnpm, "test"], cwd=target)

    print(json.dumps({
        "component": "frontend",
        "dir": a.dir,
        "port": a.port,
        "start": "pnpm dev",
        "health_url": f"http://localhost:{a.port}",
        "shadcn": "ok" if shadcn_ok else "pendente: rode `pnpm dlx shadcn@latest init` dentro do frontend",
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
