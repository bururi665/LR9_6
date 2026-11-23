"""Фикстуры: Go-бинарники собираются один раз за сессию, в временную папку."""
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
EXE = ".exe" if sys.platform == "win32" else ""


def _build(src: Path, out: Path) -> Path:
    subprocess.run(["go", "build", "-o", str(out), "."], cwd=src, check=True, timeout=180)
    return out


@pytest.fixture(scope="session")
def calculator_bin(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("bin") / f"calculator{EXE}"
    return _build(ROOT / "go" / "calculator", out)


@pytest.fixture(scope="session")
def server_url(tmp_path_factory):
    out = tmp_path_factory.mktemp("srv") / f"httpserver{EXE}"
    _build(ROOT / "go" / "httpserver", out)
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    env = {**__import__("os").environ, "ADDR": f"127.0.0.1:{port}"}
    proc = subprocess.Popen([str(out)], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        deadline = time.time() + 10
        while time.time() < deadline:
            try:
                socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.1)
        else:
            pytest.fail("HTTP-сервер не поднялся за 10 секунд")
        yield f"http://127.0.0.1:{port}"
    finally:
        proc.terminate()
        proc.wait(timeout=10)
