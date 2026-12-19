# Python–Java HTTP API Communication

Java built-in HTTP server (`Server.java`, `GET /add?a=&b=` on `127.0.0.1:5001`) paired with a Python `urllib.request` client (`client.py`).

Uses only the Python standard library and the standard JDK (`com.sun.net.httpserver`).

## Compile & Run

Terminal 1 (compile and start server; `*.class` is gitignored):

```bash
javac Server.java
java Server
```

Terminal 2 (run client):

```bash
python3 client.py
```

## Manual Integration Test

Requires `Server` running on `127.0.0.1:5001`. Do **not** pass a large limit (`O(limit²)` HTTP requests):

```bash
python3 test_client.py 5
```

Note: study notes in `thoughts/` reference port `5000` and `HTTP POST`, whereas the implementation uses port `5001` and `GET /add`.
