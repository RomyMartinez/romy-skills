#!/usr/bin/env python3
"""
Prepara a RAIZ do projeto (a pasta atual): git init, .gitignore combinado,
.editorconfig, README.md e CLAUDE.md raiz. Nunca sobrescreve arquivo existente.

Uso:
    python init_root.py --backend python|node [--frontend-port 3000] [--backend-port 8000]
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

GITIGNORE = """
# --- SO / editores
.DS_Store
Thumbs.db
.idea/
.vscode/*
!.vscode/extensions.json

# --- segredos (os .env.example são versionados)
.env
.env.*
!.env.example

# --- Node / Next
node_modules/
.next/
out/
dist/
coverage/
*.tsbuildinfo
next-env.d.ts

# --- Python
.venv/
__pycache__/
*.pyc
.pytest_cache/
.ruff_cache/
.mypy_cache/

# --- Claude Code (configurações pessoais)
.claude/settings.local.json

# --- logs do healthcheck das skills
.healthcheck-logs/
"""

EDITORCONFIG = """
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
indent_style = space
indent_size = 2
trim_trailing_whitespace = true

[*.py]
indent_size = 4

[*.md]
trim_trailing_whitespace = false
"""

GITATTRIBUTES = "* text=auto eol=lf\n"

BACKEND_INFO = {
    "python": {
        "stack": "FastAPI + LangChain/LangGraph (Python, uv)",
        "run": "cd backend && uv run uvicorn app.main:app --reload --port {port} --app-dir src",
        "test": "cd backend && uv run pytest",
    },
    "node": {
        "stack": "Fastify + TypeScript (Node, pnpm)",
        "run": "cd backend && pnpm dev",
        "test": "cd backend && pnpm test",
    },
}

README = """
# {project}

| Parte | Stack | Pasta |
|---|---|---|
| Frontend | Next.js + TypeScript + Tailwind + shadcn/ui | `frontend/` |
| Backend | {stack} | `backend/` |

## Rodando em desenvolvimento

Dois terminais:

```bash
{backend_run}
```

```bash
cd frontend && pnpm dev
```

- Frontend: http://localhost:{fport}
- Backend: http://localhost:{bport}/api/v1/health{docs}

## Variáveis de ambiente

Copie os `.env.example` de cada pasta para `.env` (backend) e `.env.local` (frontend) se ainda não existirem.
"""

CLAUDE_MD = """
# {project}

Monorepo simples com duas aplicações independentes que conversam por HTTP.
Cada pasta tem seu próprio `CLAUDE.md` com regras detalhadas, lido automaticamente quando se trabalha nela.

```
{project}/
├── frontend/   # Next.js (App Router) + TS + Tailwind + shadcn/ui · pnpm · porta {fport}
└── backend/    # {stack} · porta {bport}
```

## Como rodar
- Backend: `{backend_run}`
- Frontend: `cd frontend && pnpm dev`
- Testes: `{backend_test}` · `cd frontend && pnpm test`

## Regras que valem para o projeto todo
- **Contrato da API:** rotas sob `/api/v1`; erros SEMPRE no formato `{{ "error": {{ "code", "message", "details" }} }}`. Mudou o contrato no backend? Atualize `frontend/src/lib/api-client.ts` no mesmo commit.
- **Fronteira:** o frontend só fala com o backend via HTTP (`NEXT_PUBLIC_API_URL`). Não importe código de uma pasta na outra.
- **Segredos:** só em `.env` / `.env.local` (ignorados pelo git). Toda variável nova entra também no `.env.example` correspondente.
- **Commits:** Conventional Commits com escopo: `feat(frontend): ...`, `fix(backend): ...`, `chore: ...`.
- **Antes de dar uma tarefa como pronta:** rode lint/typecheck/testes da pasta que mudou.
- Explique o porquê das decisões técnicas, não só o código: a dona do projeto quer aprender os padrões para reaplicá-los.
"""


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        print(f"[raiz] mantido (já existia): {path.name}")
        return False
    path.write_text(content.lstrip("\n"), encoding="utf-8")
    print(f"[raiz] criado: {path.name}")
    return True


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".")
    p.add_argument("--backend", choices=["python", "node"], required=True)
    p.add_argument("--frontend-port", type=int, default=3000)
    p.add_argument("--backend-port", type=int, default=8000)
    a = p.parse_args()

    root = Path(a.root).resolve()
    project = root.name
    git = shutil.which("git")
    if not git:
        sys.exit("[raiz] ERRO: git não encontrado no PATH.")

    inside = subprocess.run([git, "rev-parse", "--is-inside-work-tree"], cwd=root,
                            capture_output=True).returncode == 0
    if inside:
        print("[raiz] já é um repositório git; mantido.")
    else:
        subprocess.run([git, "init", "-b", "main"], cwd=root, check=True)

    info = BACKEND_INFO[a.backend]
    fmt = {
        "project": project,
        "stack": info["stack"],
        "backend_run": info["run"].format(port=a.backend_port),
        "backend_test": info["test"],
        "fport": a.frontend_port,
        "bport": a.backend_port,
        "docs": f" (docs: http://localhost:{a.backend_port}/docs)" if a.backend == "python" else "",
    }
    write_if_missing(root / ".gitignore", GITIGNORE)
    write_if_missing(root / ".editorconfig", EDITORCONFIG)
    write_if_missing(root / ".gitattributes", GITATTRIBUTES)
    write_if_missing(root / "README.md", README.format(**fmt))
    write_if_missing(root / "CLAUDE.md", CLAUDE_MD.format(**fmt))


if __name__ == "__main__":
    main()
