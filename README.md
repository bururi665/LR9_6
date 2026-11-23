# Лабораторная работа №9 — Интеграция Python с Go и Rust

**Студент:** Ву Тьен Минь
**Группа:** 221331
**Вариант:** 6 — частоты слов в тексте

---

## Описание

Python-программа взаимодействует с кодом на Go и Rust. Go-калькулятор принимает строку `text` в JSON через stdin
и возвращает `total`, `unique` и словарь частот `freq` через stdout; тот же расчёт доступен через HTTP-сервер на Go (`POST /wordcount`).
Rust-часть: Библиотека `textutil` с функцией `is_palindrome` (без учёта регистра и знаков препинания) и консольной обёрткой `src/main.rs`.

## Стек технологий

- **Go:** net/http, encoding/json, тесты через `testing` и `httptest`
- **Rust:** стандартная библиотека, `cargo test`
- **Python:** subprocess, urllib, pytest

## Выполненные задания

| № | Задание | Статус | Где |
|---|---|---|---|
| Go-1 | HTTP-сервер на Go с одним эндпоинтом `POST /wordcount` (порт 8081, адрес через `ADDR`) | ✅ | `go/httpserver` |
| Go-4 | Передача данных Python → Go через JSON (stdin/stdout) | ✅ | `go/calculator`, `python/call_go.py` |
| Rust-6 | Библиотека с одной функцией | ✅ | `rust/` |

## Установка и запуск

Нужны Go 1.22+, Rust (stable), Python 3.10+.

```bash
git clone https://github.com/bururi665/LR9_6.git
cd LR9_6

# Go-калькулятор
cd go/calculator
echo '{"text": "to be or not to be"}' | go run .
cd ../..

# HTTP-сервер (порт 8081)
cd go/httpserver
go run .
```

Клиент на Python вызывает оба варианта. Перед запуском нужно собрать калькулятор и запустить сервер:

```bash
cd go/calculator && go build -o calculator.exe . && cd ../..     # на Linux/macOS: -o calculator
cd go/httpserver && go run . &                                    # сервер на :8081
python python/call_go.py
```

Rust-библиотека с консольной обёрткой:

```bash
cd rust
cargo run -- "А роза упала на лапу Азора"
```

## Структура проекта

```
go/calculator/    # JSON stdin -> JSON stdout
go/httpserver/    # HTTP-сервер, POST /wordcount
rust/             # библиотека + консольная обёртка
python/           # call_go.py, тесты pytest
```

## Тесты

```bash
cd go/calculator && go test ./... && cd ../..
cd go/httpserver && go test ./... && cd ../..
cd rust && cargo test && cd ..
pip install -r requirements-dev.txt
pytest
```

**Результат:** Go: 3 теста (calculator 1, httpserver 2), Rust: 2 (cargo test), Python: 5 passed — все прошли
