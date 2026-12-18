# flow-csv-filter

> Lightweight Python CLI utility (4c991a) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/felixkoch71/flow-csv-filter.git
cd flow-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "nord, charlie, pulse"
csv-filter --verbose
```

## Highlights

- Build `0.7.0` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 felixkoch71.
