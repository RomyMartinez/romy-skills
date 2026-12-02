---
name: "fal-img"
description: "Gera ou edita imagens via API do fal.ai (GPT Image 2, Nano Banana 2, Nano Banana Pro). Use só quando a Romy pedir fal-img ou geração pelo fal.ai, ou quando to-img, ascii2img ou plan-screen-with-ascii mandarem."
---

# fal Img

Gera e edita imagens pela API do fal.ai. Chave: `FAL_KEY` no ambiente, no `.env` do projeto ou em `~/.env`. Não mostre a chave nem grave prompts em disco.

## Localizar o script

O script `generate_image.py` (só biblioteca padrão, Python 3.10+) está no apêndice desta skill.

1. Se existir a cópia da instalação do Codex em `C:/Users/Romy/.codex/skills/fal-img/scripts/generate_image.py`, use-a pelo caminho absoluto.
2. Caso contrário, grave o script do apêndice **verbatim** num local temporário fora do projeto (scratchpad da sessão ou pasta temp do sistema). Nunca dentro de `mocks/` nem do repositório.

Python: `python3` em Linux/macOS; no Windows da Romy, `C:/Users/Romy/.local/bin/python3.12.exe`.

Rede: o script precisa alcançar `queue.fal.run`. Se o ambiente bloquear a requisição (allowlist de rede), rode no computador da Romy (Claude Code local ou shell do computador vinculado). Não tente contornar o bloqueio com outro comando.

## Pasta de saída

Quando usada para gerar mocks, salve sempre em `<raiz-do-projeto-atual>/mocks/`, usando a raiz do projeto ativo como diretório de trabalho. Identifique essa raiz pelo workspace e contexto da tarefa; se houver ambiguidade entre projetos, pergunte. Crie a pasta se não existir e passe o caminho absoluto do PNG em `--filename`. A pasta das skills não é o destino dos mocks.

## Uso

```powershell
& C:/Users/Romy/.local/bin/python3.12.exe <script>/generate_image.py --list
& C:/Users/Romy/.local/bin/python3.12.exe <script>/generate_image.py --prompt "..." --filename "<raiz>/mocks/1-a.png" --model gpt2 --resolution 1K --aspect-ratio 16:9
```

```bash
python3 <script>/generate_image.py --prompt "..." --filename "<raiz>/mocks/1-a.png" --model gpt2 --resolution 1K --aspect-ratio 16:9
```

Default: `gpt2`, `1K`, `16:9`, um PNG por chamada. Suba resolução apenas se pedido.
Edição: acrescente `--input-image path.png`; o script seleciona `/edit` e envia a referência como data URI. Referências devem ser PNG, JPEG ou WebP.
Não leia a imagem gerada de volta; informe o caminho.

| Alias | Modelo | Endpoint |
|-------|--------|----------|
| `gpt2` / `gpt` | GPT Image 2 | `openai/gpt-image-2` |
| `flash` / `nb-flash` | Nano Banana 2 | `fal-ai/nano-banana-2` |
| `pro` / `nb-pro` | Nano Banana Pro | `fal-ai/nano-banana-pro` |

Aceita os endpoints completos da tabela. Outros modelos exigem adaptar o script ao schema do endpoint antes de chamar; não reutilize parâmetros cegamente.
`--quality auto|low|medium|high` é exclusivo do GPT Image 2.
GPT usa dimensões múltiplas de 16: `1K` com `16:9` vira 1280×720 para respeitar o mínimo de pixels da API. Alguns formatos em 4K excedem o limite de pixels; o script rejeita antes de enviar. Nano Banana recebe `resolution` e `aspect_ratio`.

`--list` lista os modelos e links oficiais; não consulta preços ao vivo. Consulte o fal.ai para preços e o painel para cobranças.
`--dry-run` valida parâmetros sem gerar imagens, usar chave ou cobrar.

A API usa fila. O script informa o request ID e aguarda o resultado. Se houver erro de rede ou timeout após o envio, confira esse ID no painel antes de repetir, pois a geração pode continuar no serviço.

Várias imagens: dispare cada comando numa chamada de ferramenta independente, em paralelo; não use operadores de background do shell.

Schemas: [GPT Image 2](https://fal.ai/models/openai/gpt-image-2/api), [Nano Banana 2](https://fal.ai/models/fal-ai/nano-banana-2/api), [Nano Banana Pro](https://fal.ai/models/fal-ai/nano-banana-pro/api).

## Apêndice — generate_image.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Generate or edit PNG images through the fal.ai queue API."""
from __future__ import annotations

import argparse
import base64
import json
import math
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, build_opener, HTTPRedirectHandler, urlopen

MODELS = {"gpt2": "openai/gpt-image-2", "flash": "fal-ai/nano-banana-2", "pro": "fal-ai/nano-banana-pro"}
ALIASES = {"gpt": "gpt2", "nb-flash": "flash", "nb-pro": "pro"}
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def build_request(args):
    name = ALIASES.get(args.model, args.model)
    endpoint = MODELS.get(name, name)
    base = endpoint.removesuffix("/edit")
    if base not in MODELS.values():
        raise ValueError("Modelo não suportado. Use --list para ver os endpoints disponíveis.")
    if args.input_image:
        endpoint = base + "/edit"
    elif endpoint.endswith("/edit"):
        raise ValueError("Endpoint de edição requer --input-image.")
    body = {"prompt": args.prompt, "num_images": 1, "output_format": "png"}
    if base == MODELS["gpt2"]:
        edge = {"1K": 1024, "2K": 2048, "4K": 3840}.get(args.resolution)
        try:
            w, h = map(float, args.aspect_ratio.split(":"))
        except ValueError:
            raise ValueError("Use uma proporção como 16:9.") from None
        if not edge or not all(math.isfinite(v) and v > 0 for v in (w, h)):
            raise ValueError("Resolução ou proporção inválida.")
        if max(w / h, h / w) > 3:
            raise ValueError("GPT Image 2 suporta proporções até 3:1.")
        width = max(16, math.floor(edge * w / max(w, h) / 16 + 0.5) * 16)
        height = max(16, math.floor(edge * h / max(w, h) / 16 + 0.5) * 16)
        if width * height < 655360:
            scale = math.sqrt(655360 / (width * height))
            width, height = (math.ceil(v * scale / 16) * 16 for v in (width, height))
        if args.resolution == "1K" and args.aspect_ratio in ("16:9", "9:16"):
            width, height = (1280, 720) if args.aspect_ratio == "16:9" else (720, 1280)
        if max(width, height) > 3840 or width * height > 8294400:
            raise ValueError("Dimensões fora dos limites do GPT Image 2; use resolução menor.")
        body["image_size"] = {"width": width, "height": height}
        if args.quality:
            if args.quality not in ("auto", "low", "medium", "high"):
                raise ValueError("Qualidade inválida.")
            body["quality"] = args.quality
    else:
        ratios = ["auto", "21:9", "16:9", "3:2", "4:3", "5:4", "1:1", "4:5", "3:4", "2:3", "9:16"]
        resolutions = ["1K", "2K", "4K"]
        if base == MODELS["flash"]:
            ratios += ["4:1", "1:4", "8:1", "1:8"]
            resolutions += ["0.5K"]
        if args.aspect_ratio not in ratios or args.resolution not in resolutions:
            raise ValueError("Resolução ou proporção não suportada pelo modelo.")
        if args.quality:
            raise ValueError("--quality é exclusivo do GPT Image 2.")
        body.update(aspect_ratio=args.aspect_ratio, resolution=args.resolution)
    return endpoint, body


def load_key():
    if os.environ.get("FAL_KEY", "").strip():
        return os.environ["FAL_KEY"].strip()
    for file in (Path.cwd() / ".env", Path.home() / ".env"):
        if not file.is_file():
            continue
        match = re.search(r"^[ \t]*(?:export[ \t]+)?FAL_KEY[ \t]*=[ \t]*(.*)$", file.read_text(encoding="utf-8-sig"), re.M)
        if match:
            value = match[1].strip()
            quoted = re.fullmatch(r"(['\"])(.*?)\1\s*(?:#.*)?", value)
            key = quoted[2] if quoted else re.sub(r"\s+#.*$", "", value).strip()
            if key:
                return key
    raise ValueError("Configure FAL_KEY no ambiente, no .env do projeto ou em ~/.env.")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def http(url, *, key=None, body=None):
    parsed = urlparse(url)
    if parsed.scheme != "https" or (key and parsed.netloc != "queue.fal.run"):
        raise ValueError("URL de API inesperada.")
    headers = {"Content-Type": "application/json"} if key else {}
    if key:
        headers["Authorization"] = f"Key {key}"
    request = Request(url, data=json.dumps(body).encode() if body is not None else None, headers=headers)
    try:
        opener = build_opener(NoRedirect()) if key else None
        with (opener.open(request, timeout=60) if opener else urlopen(request, timeout=60)) as response:
            data = response.read()
    except HTTPError as exc:
        raise ValueError(f"fal.ai HTTP {exc.code}; consulte a requisição no painel fal.ai.") from None
    return json.loads(data) if key else data


def generate(args, *, key=None, request=http, wait=time.sleep, log=print):
    if not args.prompt or not args.filename:
        raise ValueError("--prompt e --filename são obrigatórios.")
    endpoint, body = build_request(args)
    if args.input_image:
        file = Path(args.input_image).expanduser()
        mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(file.suffix.lower())
        if not mime:
            raise ValueError("Use uma referência PNG, JPEG ou WebP.")
        body["image_urls"] = [f"data:{mime};base64,{base64.b64encode(file.read_bytes()).decode()}"]
    if args.dry_run:
        diagnostic = {"endpoint": endpoint, **body, "prompt": "[omitted]"}
        if "image_urls" in diagnostic:
            diagnostic["image_urls"] = ["[local reference]"]
        log(json.dumps(diagnostic, indent=2))
        return
    key = key or load_key()
    queued = request(f"https://queue.fal.run/{endpoint}", key=key, body=body)
    if not all(queued.get(field) for field in ("request_id", "status_url", "response_url")):
        raise ValueError("Resposta de fila incompleta.")
    request_id = queued["request_id"]
    log(f"Request ID: {request_id}")
    deadline = time.monotonic() + 1200
    while True:
        status = request(queued["status_url"], key=key)
        if status.get("status") == "COMPLETED":
            if status.get("error"):
                raise ValueError(f"A geração falhou; consulte a requisição {request_id} no painel fal.ai.")
            break
        if status.get("status") not in ("IN_QUEUE", "IN_PROGRESS"):
            raise ValueError("Estado de fila inesperado.")
        if time.monotonic() > deadline:
            raise ValueError(f"Tempo de espera excedido. A requisição {request_id} pode continuar no fal.ai; verifique o painel antes de repetir.")
        wait(2)
    result = request(queued["response_url"], key=key)
    images = result.get("images") or []
    if not images or not images[0].get("url"):
        raise ValueError("O fal.ai não retornou uma imagem.")
    url = images[0]["url"]
    if url.startswith("data:"):
        prefix = "data:image/png;base64,"
        if not url.startswith(prefix):
            raise ValueError("Formato de imagem inesperado.")
        raw = base64.b64decode(url[len(prefix):], validate=True)
    else:
        raw = request(url)  # Do not forward the API key to the image CDN.
    if not raw.startswith(PNG_SIGNATURE):
        raise ValueError("A resposta não contém um PNG válido.")
    output = Path(args.filename).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(raw)
    log(f"Image saved to: {output}")
    log(f"Model: {endpoint}")
    return output


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="fal.ai image generation; key: FAL_KEY in environment or .env")
    parser.add_argument("--list", action="store_true", help="List configured models and pricing links")
    parser.add_argument("--top", action="store_true", help="Compatibility flag for --list")
    parser.add_argument("--prompt")
    parser.add_argument("--filename")
    parser.add_argument("--model", default="gpt2")
    parser.add_argument("--resolution", default="1K")
    parser.add_argument("--aspect-ratio", default="16:9")
    parser.add_argument("--quality")
    parser.add_argument("--input-image")
    parser.add_argument("--dry-run", action="store_true", help="Validate without network calls or charges")
    return parser.parse_args(argv)


def main():
    args = parse_args()
    if args.list:
        for alias, endpoint in MODELS.items():
            print(f"{alias:<8} {endpoint} https://fal.ai/models/{endpoint}")
        return
    try:
        generate(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```