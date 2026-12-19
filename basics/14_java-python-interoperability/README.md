# Java–Python Interoperability

Python CLI (`main.py`) invoking a compiled Java class (`Statement.java`) via `subprocess.run`.

Uses only the Python standard library and JDK 9+ (`List.of`).

## Compile & Run

Run from this directory (compiled `*.class` artifacts are gitignored):

```bash
javac Statement.java
python3 main.py
```

## Manual Test Script

```bash
javac Statement.java
python3 test_main.py
```

Note: `Statement.class` was untracked from Git (`git rm --cached`); recompile with `javac Statement.java` whenever running locally.
