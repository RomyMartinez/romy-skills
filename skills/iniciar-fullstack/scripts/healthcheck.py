#!/usr/bin/env python3
"""
Sobe frontend e backend, espera os dois responderem e encerra os processos.
Prova que o projeto está realmente rodando, não só criado.

Uso (da raiz do projeto):
    python healthcheck.py --backend python|node [--frontend-port 3000] [--backend-port 8000]
                          [--timeout 120] [--keep]

--keep deixa os servidores rodando depois da checagem (Ctrl+C para parar).
Sai com código 0 se ambos responderem; 1 caso contrário.
"""
from __future__ import annotations

import argparse
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

IS_WIN = os.name == "nt"


def backend_cmd(kind: str, port: int) -> list[str]:
    if kind == "python":
        return [shutil.which("uv") or "uv", "run", "uvicorn", "app.main:app", "--reload",
                "--port", str(port), "--app-dir", "src"]
    return [shutil.which("pnpm") or "pnpm", "dev"]


def start(cmd: list[str], cwd: Path, log_path: Path) -> subprocess.Popen:
    log = open(log_path, "w", encoding="utf-8")
    # Grupo de processos próprio para conseguir matar a árvore inteira (pnpm → next → workers).
    kwargs: dict = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if IS_WIN else {
        "start_new_session": True}
    return subprocess.Popen(cmd, cwd=cwd, stdout=log, stderr=subprocess.STDOUT, **kwargs)


def stop(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    if IS_WIN:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    else:
        try:
            os.killpg(proc.pid, signal.SIGTERM)
            proc.wait(timeout=10)
        except (ProcessLookupError, subprocess.TimeoutExpired):
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass


def wait_ok(url: str, proc: subprocess.Popen, timeout: float) -> tuple[bool, str]:
    deadline = time.time() + timeout
    last = ""
    while time.time() < deadline:
        if proc.poll() is not None:
            return False, f"processo encerrou (código {proc.returncode})"
        try:
            with urllib.request.urlopen(url, timeout=10) as r:
                if r.status == 200:
                    return True, r.read(300).decode("utf-8", "replace")
                last = f"HTTP {r.status}"
        except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
            last = str(e)
        time.sleep(1.5)
    return False, f"tempo esgotado ({last})"


def tail(path: Path, n: int = 25) -> str:
    try:
        return "\n".join(path.read_text(encoding="utf-8", errors="replace").splitlines()[-n:])
    except OSError:
        return ""


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".")
    p.add_argument("--backend", choices=["python", "node"], required=True)
    p.add_argument("--frontend-port", type=int, default=3000)
    p.add_argument("--backend-port", type=int, default=8000)
    p.add_argument("--timeout", type=float, default=120)
    p.add_argument("--keep", action="store_true")
    a = p.parse_args()

    root = Path(a.root).resolve()
    logs = root / ".healthcheck-logs"
    logs.mkdir(exist_ok=True)

    services = {
        "backend": (backend_cmd(a.backend, a.backend_port), root / "backend",
                    f"http://localhost:{a.backend_port}/api/v1/health"),
        "frontend": ([shutil.which("pnpm") or "pnpm", "dev"], root / "frontend",
                     f"http://localhost:{a.frontend_port}"),
    }
    procs: dict[str, subprocess.Popen] = {}
    ok_all = True
    try:
        for name, (cmd, cwd, _) in services.items():
            print(f"[health] subindo {name}…", flush=True)
            procs[name] = start(cmd, cwd, logs / f"{name}.log")
        for name, (_, _, url) in services.items():
            ok, info = wait_ok(url, procs[name], a.timeout)
            ok_all &= ok
            mark = "OK " if ok else "FALHOU"
            print(f"[health] {mark} {name:<8} {url}", flush=True)
            if not ok:
                print(f"         motivo: {info}\n--- últimas linhas de {name}.log ---\n"
                      f"{tail(logs / f'{name}.log')}\n---", flush=True)
        if a.keep and ok_all:
            print("[health] servidores rodando. Ctrl+C para parar.", flush=True)
            while all(p.poll() is None for p in procs.values()):
                time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        for proc in procs.values():
            stop(proc)
        if ok_all:
            shutil.rmtree(logs, ignore_errors=True)
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
