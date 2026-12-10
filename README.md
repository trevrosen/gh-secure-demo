# fibkit

A tiny Python library for generating Fibonacci numbers.

> **Note:** This repository is a demonstration target for
> [`gh secure`](https://github.com/GitHubSecurityLab/gh-secure). It intentionally
> models a small open source library with a minimal security posture. It is not
> published to PyPI.

## Install

Download a wheel from the [latest release](https://github.com/trevrosen/gh-secure-demo/releases/latest):

```sh
pip install fibkit-*.whl
```

Or install from source:

```sh
pip install git+https://github.com/trevrosen/gh-secure-demo.git
```

## Usage

```python
from fibkit import fibonacci, fibonacci_up_to

fibonacci(7)          # [0, 1, 1, 2, 3, 5, 8]  (first 7 numbers)
fibonacci_up_to(10)   # [0, 1, 1, 2, 3, 5, 8]  (all numbers <= 10)
```

## Development

```sh
python -m venv .venv && source .venv/bin/activate
pip install -e '.[test]'
pytest
```

## Releases

Every merge to `main` that passes the tests publishes a GitHub release with
the built wheel and source distribution attached.

## Contributing

Pull requests are welcome. Please open an issue first for larger changes.

## License

[MIT](LICENSE)
