# Python

A Python learning repository containing independent exercises, experiments, and small projects across fundamentals, cryptology, and networking.

The standalone CSV-to-Excel utility (`csv-to-excel`) now lives outside this repository as a sibling directory: `../csv-to-excel`.

---

## Repository Structure

```text
Python/
├── basics/
│   ├── finance_calculators/           # 01–09: independent stdlib calculator exercises
│   ├── 10_alternative-if-else/        # if/else chain vs dictionary lookup + script test
│   ├── json_basics/
│   │   ├── 11_json-reading/           # Reading JSON (stdlib)
│   │   ├── 12_json-writing/           # Writing JSON + Hypothesis pytest suite (.venv)
│   │   └── 13_json-configs-code/      # Config-driven runner + example script test
│   ├── 14_java-python-interoperability/ # Python subprocess calling Java class
│   └── 15_terminal-from-python/       # os module snippets and notes
├── cryptology/                        # Caesar, Vigenère, and RSA exercises (.venv)
├── intermediate/
│   └── 02_news-feed/                  # Empty placeholder directory
└── networks/
    ├── 01_caps-socket-tcp/            # Single-connection TCP echo server/client
    ├── 02_api_python-java-intercommunication/ # Java HTTP server + Python client
    └── 03_universal-unforgeability-learning/  # RSA signature lock-server prototype
```

---

## Environments & Dependencies

Most exercises use only the Python standard library and run with system `python3`.

Only projects that require third-party packages or `pytest` have their own isolated `.venv` and `pyproject.toml`:

| Project | Virtual Environment | Dependency Spec | Purpose |
|---|---|---|---|
| `basics/json_basics/12_json-writing` | `basics/json_basics/12_json-writing/.venv` | `pyproject.toml` | `hypothesis`, `pytest` (dev) |
| `cryptology` | `cryptology/.venv` | `pyproject.toml` | `english-words`, `pytest` (dev) |
| `../csv-to-excel` *(outside repo)* | `../csv-to-excel/.venv` | `../csv-to-excel/pyproject.toml` | `openpyxl`, optional `pandas` (`debug`), `pytest` (dev) |

Activate a project environment from inside its directory:

```bash
cd <project-dir>
source .venv/bin/activate
```

---

## Running Tests

There is intentionally **no root-level pytest configuration**. Run tests from inside the relevant project directory using that project's `.venv`:

```bash
# JSON writing (Hypothesis property-based test)
cd basics/json_basics/12_json-writing
.venv/bin/python -m pytest

# Cryptology (configured for future pytest tests)
cd cryptology
.venv/bin/python -m pytest
```

Projects marked `manual` or `integration` (or script-style checks such as `basics/10_alternative-if-else/at_if_then_else_test.py`, `basics/json_basics/13_json-configs-code/test_example_json_config_based_implementation.py`, `basics/14_java-python-interoperability/test_main.py`, and `networks/02_api_python-java-intercommunication/test_client.py`) are **not** run via root pytest discovery; see each project's README for manual invocation.

---

## Development Approach

1. Keep exercises independent—avoid unnecessary cross-project imports or shared environments.
2. Run each exercise from its own directory when it relies on relative paths (`file.json`, `data.json`, `configs.json`, `map.py`, or compiled Java classes).
3. See individual project READMEs (`basics/14_java-python-interoperability/`, `cryptology/`, `networks/02_api_python-java-intercommunication/`, `networks/03_universal-unforgeability-learning/`) for usage notes and known issues.
