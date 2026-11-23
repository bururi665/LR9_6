"""Вызов Go-бинаря как подпроцесса (JSON через stdin/stdout)
и обращение к Go HTTP-серверу.

Перед запуском:
    cd go/calculator && go build -o calculator.exe .
    cd go/httpserver && go build -o httpserver.exe .
"""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CALC = ROOT / "go" / "calculator" / ("calculator.exe" if sys.platform == "win32" else "calculator")
SERVER_URL = "http://localhost:8081/wordcount"


def call_binary(payload: dict) -> dict:
    proc = subprocess.run(
        [str(CALC)],
        input=json.dumps(payload).encode(),
        capture_output=True,
        check=True,
        timeout=10,
    )
    return json.loads(proc.stdout)


def call_http(payload: dict) -> dict:
    req = urllib.request.Request(
        SERVER_URL,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read())


if __name__ == "__main__":
    payload = json.loads('{"text": "to be or not to be"}')
    res = call_binary(payload)
    print("subprocess:", res["total"], res["unique"])
    try:
        res = call_http(payload)
        print("http:", res["total"], res["unique"])
    except OSError as exc:
        print("HTTP-сервер не запущен:", exc)
