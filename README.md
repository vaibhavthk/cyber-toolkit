# cyber-toolkit

A lightweight collection of standalone cybersecurity utilities, test datasets, and quick-reference notes built for learning, blue-team triage, and everyday security checks.

## Structure

- `tools/` - Small Python CLI utilities (stdlib-first)
- `notes/` - Concise cheat sheets and hardening checklists
- `data/` - Sample logs, headers, and mock datasets for testing
- `tests/` - Unit tests for core utilities

## Usage

Run any tool directly with Python 3 from the repository root:

```bash
python tools/sha256_hasher.py --help
```

> **Note:** Intended strictly for authorized testing, defensive analysis, and education.

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## Contributing

Add standalone tools to `tools/`, concise reference guides to `notes/`, and mock test inputs to `data/`.

## License

MIT
