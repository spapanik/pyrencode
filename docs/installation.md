# Installation

## Using uv

[uv] is an extremely fast Python package installer.
You can use it to install `pyrencode` and try it out:

```console
$ uv pip install pyrencode
```

## Using a PEP 621 compliant build backend

[PEP 621] is the standard way to store your dependencies in a `pyproject.toml` file.
You can add `pyrencode` to your `pyproject.toml` file:

```toml
[project]
dependencies = [
    "pyrencode",
]
```

## Python Version Requirement

The current source tree requires Python 3.11 or newer.

[uv]: https://github.com/astral-sh/uv
[PEP 621]: https://peps.python.org/pep-0621/
