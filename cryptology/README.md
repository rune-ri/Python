# Cryptology Exercises

Collection of Caesar cipher, Vigenère cipher, and RSA key generation exercises.

## Environment & Dependencies

```bash
source .venv/bin/activate
# Or recreate:
python3 -m venv .venv
.venv/bin/pip install "english-words>=2.0" "pytest>=8"
```

Declared in `pyproject.toml`:
- Runtime: `english-words` (required by `caesar_cipher/caesar_decrypt_unknown_key.py`, imported by `caesar.py`)
- Dev: `pytest`

## Running Exercises

Because the existing modules use local bare imports (`from map import alphabet_map`, etc.), run each tool from inside its own subdirectory:

```bash
# Caesar cipher (see caesar_cipher/how-to-use.md)
cd caesar_cipher
../.venv/bin/python caesar.py encrypt|decrypt|bruteforce|cryptanalysis|chi

# Vigenère cipher (see vigenere_cipher/how_to_use.md)
cd vigenere_cipher
../.venv/bin/python main.py encrypt <key> <string>
../.venv/bin/python main.py decrypt <key> <string>

# RSA key generation (stdlib only)
cd rsa_key_generation
python3 main.py <p> <q> <e>
```

## Pytest

Run ordinary tests from this directory (excludes tests marked `manual` or `integration`):

```bash
.venv/bin/python -m pytest
```

To run marked special tests explicitly:

```bash
.venv/bin/python -m pytest -m manual
.venv/bin/python -m pytest -m integration
```

No pytest test files exist in `cryptology/` yet.

## Known Preserved Issues

- `vigenere_cipher/vigenere_decrypt_with_key_simple.py` contains a broken relative import (`from ..caesar_cipher.caesar_decrypt_known_key import decryptCaesar`) and passes the full `key` string instead of a single character.
- `vigenere_cipher/trials.py` is an older draft with known bugs.
- `caesar_cipher/caesar.py` prompts for a "numeric key" even though `alphabet_map` expects a letter (`a`–`z`), and imports `english_words` eagerly for all modes.
- `map.py` is duplicated between `caesar_cipher/` and `vigenere_cipher/`.
