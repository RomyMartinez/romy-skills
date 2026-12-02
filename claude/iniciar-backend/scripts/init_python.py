#!/usr/bin/env python3
"""
Cria o backend Python: FastAPI + LangChain/LangGraph, com arquitetura em camadas
(api → services → domain ← infrastructure / ai), contrato de erro padronizado,
testes e CLAUDE.md.

Uso (a partir da raiz do projeto):
    python init_python.py [--dir backend] [--port 8000] [--frontend-url http://localhost:3000]

Requer: uv (https://docs.astral.sh/uv/). Funciona em Windows, macOS e Linux.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

DEPS = ["fastapi[standard]", "pydantic-settings", "python-dotenv", "langchain", "langgraph", "langchain-openai"]
DEV_DEPS = ["pytest", "ruff"]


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
PYPROJECT = """
[project]
name = "__SLUG__-backend"
version = "0.1.0"
description = "Backend de __PROJECT__"
requires-python = ">=3.12"
dependencies = []

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/app"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]

[tool.ruff]
line-length = 100
src = ["src", "tests"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B", "SIM"]
"""

MAIN = '''
"""Ponto de entrada: monta o app. Nenhuma regra de negócio aqui."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import setup_logging


@asynccontextmanager
async def lifespan(_: FastAPI):
    setup_logging()
    # Abra aqui conexões que vivem o app inteiro (banco, cache) e feche depois do yield.
    yield


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, version=settings.version, lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    register_exception_handlers(app)
    app.include_router(api_router, prefix="/api/v1")
    return app


app = create_app()
'''

CONFIG = '''
"""Configuração tipada lida do .env (pydantic-settings). Um único lugar para variáveis."""
from functools import lru_cache

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# Coloca o .env no ambiente do processo. Necessário porque as bibliotecas de LLM
# (LangChain, SDKs) leem a chave direto de os.environ, ex.: OPENAI_API_KEY.
load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "__PROJECT__"
    version: str = "0.1.0"
    environment: str = "development"
    cors_origins: list[str] = ["__FRONTEND_URL__"]

    # LLM: troque provedor/modelo pelo .env. Ex.: LLM_MODEL=anthropic:claude-sonnet-4-5
    # (instale o pacote do provedor: uv add langchain-anthropic)
    llm_model: str = "openai:gpt-4o-mini"
    llm_temperature: float = 0.2


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
'''

LOGGING = '''
import logging

from app.core.config import settings


def setup_logging() -> None:
    logging.basicConfig(
        level=logging.DEBUG if settings.environment == "development" else logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )
'''

EXCEPTIONS = '''
"""
Contrato de erro da API. TODA resposta de erro tem o mesmo formato:
    { "error": { "code": "snake_case", "message": "texto legível", "details": ... } }
O frontend depende disso (ApiError em lib/api-client.ts). Não mude sem mudar lá.
"""
import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger(__name__)


class AppError(Exception):
    """Erro de domínio/aplicação. Services levantam isto; a API converte em JSON."""

    status_code = 400
    code = "bad_request"

    def __init__(self, message: str, *, code: str | None = None, details: Any = None):
        super().__init__(message)
        self.message = message
        self.code = code or self.code
        self.details = details


class NotFoundError(AppError):
    status_code = 404
    code = "not_found"


class ServiceUnavailableError(AppError):
    status_code = 503
    code = "service_unavailable"


def _body(code: str, message: str, details: Any = None) -> dict:
    return {"error": {"code": code, "message": message, "details": details}}


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def _app_error(_: Request, exc: AppError):
        body = _body(exc.code, exc.message, exc.details)
        return JSONResponse(status_code=exc.status_code, content=body)

    @app.exception_handler(RequestValidationError)
    async def _validation(_: Request, exc: RequestValidationError):
        body = _body("validation_error", "Dados inválidos", exc.errors())
        return JSONResponse(status_code=422, content=body)

    @app.exception_handler(StarletteHTTPException)
    async def _http(_: Request, exc: StarletteHTTPException):
        code = {404: "not_found", 405: "method_not_allowed"}.get(exc.status_code, "http_error")
        return JSONResponse(status_code=exc.status_code, content=_body(code, str(exc.detail)))

    @app.exception_handler(Exception)
    async def _unhandled(_: Request, exc: Exception):
        logger.exception("Erro não tratado", exc_info=exc)
        body = _body("internal_error", "Erro interno do servidor")
        return JSONResponse(status_code=500, content=body)
'''

ROUTER = '''
from fastapi import APIRouter

from app.api.v1.routes import chat, health

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
'''

DEPS_PY = '''
"""
Injeção de dependência: aqui se decide QUAL implementação cada service recebe.
Nos testes, sobrescreva com app.dependency_overrides[get_chat_service] = ...
"""
from functools import lru_cache

from app.ai.llm import LangChainLLM
from app.services.chat_service import ChatService


@lru_cache
def get_chat_service() -> ChatService:
    return ChatService(llm=LangChainLLM())
'''

HEALTH_ROUTE = '''
from fastapi import APIRouter

from app.core.config import settings
from app.schemas.health import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok", service=settings.app_name, version=settings.version)
'''

CHAT_ROUTE = '''
"""Controller: só traduz HTTP <-> service. Sem regra de negócio, sem LangChain aqui."""
from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import get_chat_service
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService

router = APIRouter()


@router.post("", response_model=ChatResponse)
async def chat(
    body: ChatRequest, service: Annotated[ChatService, Depends(get_chat_service)]
) -> ChatResponse:
    answer = await service.answer(body.message)
    return ChatResponse(answer=answer)
'''

SCHEMA_HEALTH = '''
from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str
    version: str
'''

SCHEMA_CHAT = '''
"""DTOs: o formato de entrada/saída da API. Validação acontece aqui, na borda."""
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    answer: str
'''

PORTS = '''
"""
Portas (interfaces) do domínio. O domínio diz O QUE precisa, sem saber COMO.
Isto é a Inversão de Dependência (o D do SOLID): services dependem destes
contratos, e a implementação concreta (LangChain, OpenAI, um fake de teste) é
injetada em api/deps.py.
"""
from typing import Protocol


class LLMPort(Protocol):
    async def complete(self, system: str, user: str) -> str: ...
'''

CHAT_SERVICE = '''
"""Caso de uso: responder uma mensagem. Testável sem rede (veja tests/unit)."""
from app.ai.prompts import load_prompt
from app.domain.ports import LLMPort


class ChatService:
    def __init__(self, llm: LLMPort) -> None:
        self._llm = llm
        self._system = load_prompt("system")

    async def answer(self, message: str) -> str:
        return await self._llm.complete(system=self._system, user=message.strip())
'''

LLM = '''
"""
Adaptador LangChain que implementa LLMPort.
init_chat_model aceita "provedor:modelo" (openai:gpt-4o-mini, anthropic:..., google_genai:...),
então trocar de provedor é mudar LLM_MODEL no .env e instalar o pacote do provedor.
"""
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage

from app.core.config import settings
from app.core.exceptions import ServiceUnavailableError


class LangChainLLM:
    def __init__(self, model: str | None = None) -> None:
        self._model_name = model or settings.llm_model
        self._model = None  # criado só no primeiro uso: o app sobe mesmo sem chave de API

    def _get_model(self):
        if self._model is None:
            try:
                self._model = init_chat_model(
                    self._model_name, temperature=settings.llm_temperature
                )
            except Exception as exc:  # chave ausente, pacote do provedor faltando etc.
                raise ServiceUnavailableError(
                    "LLM não configurado. Defina a chave do provedor no backend/.env.",
                    code="llm_not_configured",
                    details=str(exc),
                ) from exc
        return self._model

    async def complete(self, system: str, user: str) -> str:
        response = await self._get_model().ainvoke(
            [SystemMessage(content=system), HumanMessage(content=user)]
        )
        return str(response.content)
'''

PROMPTS_INIT = '''
"""Prompts vivem em arquivos .md: versionados no git, revisáveis sem mexer em código."""
from functools import cache
from pathlib import Path

_DIR = Path(__file__).parent


@cache
def load_prompt(name: str) -> str:
    return (_DIR / f"{name}.md").read_text(encoding="utf-8").strip()
'''

SYSTEM_PROMPT = """
Você é o assistente de __PROJECT__. Responda em português do Brasil, de forma clara e objetiva.
"""

CONFTEST = '''
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
'''

TEST_HEALTH = '''
def test_health_ok(client):
    r = client.get("/api/v1/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_rota_inexistente_usa_envelope_de_erro(client):
    r = client.get("/api/v1/nao-existe")
    assert r.status_code == 404
    assert r.json()["error"]["code"] == "not_found"


def test_validacao_usa_envelope_de_erro(client):
    r = client.post("/api/v1/chat", json={"message": ""})
    assert r.status_code == 422
    assert r.json()["error"]["code"] == "validation_error"
'''

TEST_CHAT = '''
"""Teste unitário com um LLM falso: rápido, sem rede, sem custo. É o ganho da porta LLMPort."""
import asyncio

from app.api.deps import get_chat_service
from app.main import app
from app.services.chat_service import ChatService


class FakeLLM:
    async def complete(self, system: str, user: str) -> str:
        return f"eco: {user}"


def test_service_usa_o_llm_injetado():
    service = ChatService(llm=FakeLLM())
    assert asyncio.run(service.answer("  oi ")) == "eco: oi"


def test_rota_chat_com_llm_falso(client):
    app.dependency_overrides[get_chat_service] = lambda: ChatService(llm=FakeLLM())
    r = client.post("/api/v1/chat", json={"message": "olá"})
    assert r.status_code == 200
    assert r.json() == {"answer": "eco: olá"}
'''

ENV_EXAMPLE = """
ENVIRONMENT=development
CORS_ORIGINS=["__FRONTEND_URL__"]
LLM_MODEL=openai:gpt-4o-mini
OPENAI_API_KEY=
"""

CLAUDE_MD = """
# Backend — __PROJECT__ (Python)

FastAPI + LangChain/LangGraph. Gerenciador: **uv**. Python >= 3.12.

## Comandos
- `uv run uvicorn app.main:app --reload --port __PORT__ --app-dir src` — dev em http://localhost:__PORT__ (docs em `/docs`)
- `uv run pytest` · `uv run ruff check .` · `uv run ruff format .`
- `uv add <pacote>` / `uv add --dev <pacote>`

## Arquitetura em camadas
```
src/app/
├── main.py            # monta o app (CORS, handlers, routers). Sem regra de negócio.
├── core/              # config (pydantic-settings), logging, exceções e contrato de erro
├── api/
│   ├── deps.py        # injeção de dependência: qual implementação cada service recebe
│   └── v1/routes/     # controllers: HTTP <-> service. Finos.
├── schemas/           # DTOs Pydantic (entrada/saída da API)
├── services/          # casos de uso / regra de negócio
├── domain/            # entidades e PORTAS (Protocols): o que o negócio precisa
├── infrastructure/    # implementações concretas: db/, repositories/, clientes externos
└── ai/
    ├── llm.py         # adaptador LangChain que implementa LLMPort
    ├── prompts/       # prompts em .md, carregados com load_prompt()
    ├── chains/        # LCEL chains
    ├── agents/        # grafos LangGraph
    ├── tools/         # @tool do LangChain
    └── retrievers/    # RAG
tests/{unit,integration}/
```
Direção das dependências: `api → services → domain ← (infrastructure, ai)`.
- Rotas não importam LangChain nem banco; chamam services.
- Services dependem de portas em `domain/ports.py`, nunca de uma classe concreta.
- Implementações concretas são ligadas em `api/deps.py`. Para testar, use `app.dependency_overrides` com um fake.
- Prompt novo = arquivo novo em `ai/prompts/`. Não escreva prompt longo dentro de código.

## Contrato da API (design system do backend)
- Versionamento: tudo sob `/api/v1`.
- Sucesso: o próprio objeto do schema (sem envelope `data`).
- Erro, SEMPRE: `{ "error": { "code": "snake_case", "message": "...", "details": ... } }`.
  Levante `AppError` / `NotFoundError` / `ServiceUnavailableError` (core/exceptions.py), nunca `JSONResponse` manual. O frontend lê esse formato em `ApiError`.
- Rotas: substantivos no plural (`/tasks`, `/tasks/{id}`); verbo vem do método HTTP.
- Nomes: `snake_case` em Python e no JSON. Classes em `PascalCase`. Um router por recurso.
- Status: 200 leitura, 201 criação, 204 sem corpo, 404 não encontrado, 422 validação, 503 dependência externa fora.
- Configuração só via `core/config.py` (nunca `os.getenv` espalhado).

## LLM
- Modelo definido por `LLM_MODEL` no `.env` (`provedor:modelo`). Trocar provedor = mudar a variável + `uv add langchain-<provedor>`.
- Sem chave configurada, o app sobe normal e `/api/v1/chat` responde 503 `llm_not_configured`.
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
    uv = which_or_die("uv")

    sub = lambda s: (  # noqa: E731
        s.replace("__PROJECT__", project).replace("__SLUG__", slug(project))
        .replace("__PORT__", str(a.port)).replace("__FRONTEND_URL__", a.frontend_url)
    )
    app_dir = target / "src" / "app"
    files = {
        "pyproject.toml": sub(PYPROJECT),
        "src/app/__init__.py": "",
        "src/app/main.py": MAIN,
        "src/app/core/__init__.py": "",
        "src/app/core/config.py": sub(CONFIG),
        "src/app/core/logging.py": LOGGING,
        "src/app/core/exceptions.py": EXCEPTIONS,
        "src/app/api/__init__.py": "",
        "src/app/api/deps.py": DEPS_PY,
        "src/app/api/v1/__init__.py": "",
        "src/app/api/v1/router.py": ROUTER,
        "src/app/api/v1/routes/__init__.py": "",
        "src/app/api/v1/routes/health.py": HEALTH_ROUTE,
        "src/app/api/v1/routes/chat.py": CHAT_ROUTE,
        "src/app/schemas/__init__.py": "",
        "src/app/schemas/health.py": SCHEMA_HEALTH,
        "src/app/schemas/chat.py": SCHEMA_CHAT,
        "src/app/services/__init__.py": "",
        "src/app/services/chat_service.py": CHAT_SERVICE,
        "src/app/domain/__init__.py": "",
        "src/app/domain/ports.py": PORTS,
        "src/app/domain/entities.py": '"""Entidades do domínio (dataclasses/Pydantic puros, sem framework)."""\n',
        "src/app/infrastructure/__init__.py": "",
        "src/app/infrastructure/db/__init__.py": "",
        "src/app/infrastructure/repositories/__init__.py": "",
        "src/app/ai/__init__.py": "",
        "src/app/ai/llm.py": LLM,
        "src/app/ai/prompts/__init__.py": PROMPTS_INIT,
        "src/app/ai/prompts/system.md": sub(SYSTEM_PROMPT),
        "src/app/ai/chains/__init__.py": "",
        "src/app/ai/agents/__init__.py": "",
        "src/app/ai/tools/__init__.py": "",
        "src/app/ai/retrievers/__init__.py": "",
        "tests/__init__.py": "",
        "tests/conftest.py": CONFTEST,
        "tests/unit/__init__.py": "",
        "tests/unit/test_chat_service.py": TEST_CHAT,
        "tests/integration/__init__.py": "",
        "tests/integration/test_health.py": TEST_HEALTH,
        ".env.example": sub(ENV_EXAMPLE),
        ".env": sub(ENV_EXAMPLE),
        ".python-version": "3.12\n",
        ".gitignore": ".venv/\n__pycache__/\n.pytest_cache/\n.ruff_cache/\n.env\n",
        "CLAUDE.md": sub(CLAUDE_MD),
    }
    for rel, content in files.items():
        write(target / rel, content)
    assert app_dir.exists()

    # Dependências pelo uv (resolve as versões atuais e gera uv.lock).
    run([uv, "add", *DEPS], cwd=target)
    run([uv, "add", "--dev", *DEV_DEPS], cwd=target)

    # Verificação: lint e testes precisam passar.
    run([uv, "run", "ruff", "format", "."], cwd=target)
    run([uv, "run", "ruff", "check", "--fix", "."], cwd=target)
    run([uv, "run", "pytest", "-q"], cwd=target)

    print(json.dumps({
        "component": "backend",
        "type": "python",
        "dir": a.dir,
        "port": a.port,
        "start": f"uv run uvicorn app.main:app --reload --port {a.port} --app-dir src",
        "health_url": f"http://localhost:{a.port}/api/v1/health",
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
