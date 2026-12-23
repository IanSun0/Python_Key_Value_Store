# Python Key-Value Store

An in-memory key-value store in Python, inspired by Redis, with key expiry and crash recovery.

## Features

- Six commands: PING, SET, GET, DELETE, EXPIRE, TTL
- Handles many clients at once with asyncio
- Keys can expire, with a cleanup every second
- Crash recovery: every change is logged and replayed on startup

## How to run

With Docker:

```
docker build -t key_value_store .
docker run -p 6380:6380 key_value_store
```

Without Docker:

```
python3 server.py
```

Then connect from another terminal:

```
nc localhost 6380
```

## Design

The server reads a line, the parser splits it into a command and its arguments, and the handler runs it on the store. Every write also goes to a log file, which is replayed on startup.

## Benchmark

About 13,400 SET commands per second from one client on a MacBook Air.

The log file is reopened on every write. Keeping it open is the next speed-up.

## Tests

Run with `pytest`. The tests cover the store, parser, handler and expiry.