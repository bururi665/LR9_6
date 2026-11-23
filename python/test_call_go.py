import json
import urllib.error
import urllib.request

import pytest

import call_go

PAYLOAD = json.loads('{"text": "to be or not to be"}')


def test_subprocess_roundtrip(calculator_bin, monkeypatch):
    monkeypatch.setattr(call_go, "CALC", calculator_bin)
    res = call_go.call_binary(PAYLOAD)
    assert res["total"] == 6
    assert res["unique"] == 4
    assert res["freq"]["to"] == 2


def test_subprocess_rejects_broken_json(calculator_bin):
    import subprocess

    proc = subprocess.run([str(calculator_bin)], input=b"{oops", capture_output=True, timeout=10)
    assert proc.returncode != 0
    assert b"bad input" in proc.stderr


def test_http_roundtrip(server_url, monkeypatch):
    monkeypatch.setattr(call_go, "SERVER_URL", server_url + "/wordcount")
    res = call_go.call_http(PAYLOAD)
    assert res["total"] == 6
    assert res["unique"] == 4
    assert res["freq"]["to"] == 2


def test_http_bad_json_gives_400(server_url):
    req = urllib.request.Request(server_url + "/wordcount", data=b"{oops")
    with pytest.raises(urllib.error.HTTPError) as exc:
        urllib.request.urlopen(req, timeout=10)
    assert exc.value.code == 400


def test_http_get_not_allowed(server_url):
    with pytest.raises(urllib.error.HTTPError) as exc:
        urllib.request.urlopen(server_url + "/wordcount", timeout=10)
    assert exc.value.code == 405
