# Universal Unforgeability Learning Prototype

Educational RSA signature verification prototype (`key_generation.py` and TCP JSON-lines `lock_server.py` on `127.0.0.1:9999`).

Uses only the Python standard library (requires **Python 3.8+** for `math.isqrt` and modular `pow(e, -1, phi)`).

## Running

```bash
python3 key_generation.py
```

## Known Preserved Issues

- `lock_server.py` currently has a `SyntaxError` on line 94 (`if calculated_data = data:`) and a `NameError` on line 143 (`AF_INET, SOCK_STREAM` missing the `socket.` prefix).
- `key_generation.py` does not check `math.gcd(e, phi) == 1` before calling `pow(e, -1, phi)`.
- 32-bit primes and textbook RSA are strictly educational and **not** cryptographically secure.
