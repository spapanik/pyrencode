# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog], and this project adheres to [Semantic Versioning].

## [Unreleased]

### Removed

- Dropped support for Python 3.9 and 3.10

## [0.3.0] - 2025-01-31

### Changed

- Changed implementation to use an Encoder and a Decoder class
- Switched the package license from LGPL-3.0+ to BSD-3-Clause

### Added

- Added type hints

### Removed

- Removed changelog from the published wheel
- Dropped support for Python 3.7 and 3.8

## [0.2.0] - 2021-12-25

### Added

- Added Python 3.10 support
- Added the `py.typed` marker for type checkers
- Added a changelog

### Changed

- Switched the package license from MIT to LGPL-3.0+

### Removed

- Dropped Python 3.6 support

## [0.1.4] - 2018-10-06

### Changed

- Updated the author metadata in `pyproject.toml` and the version in `setup.py`

## [0.1.3] - 2018-10-06

### Changed

- Moved the package under `src/` and introduced Poetry for development
- Aligned the package version in `setup.py` and `pyproject.toml`

### Removed

- Dropped support for Python 3.2 through 3.5

## [0.0.5] - 2017-08-05

### Changed

- Declared the test dependencies from `requirements_test.txt` in `setup.py`

## [0.0.4] - 2016-09-26

### Added

- Included the `pyrencode.settings` subpackage in the package list
- Added round-trip tests for encoding and decoding

### Changed

- Switched from distutils to setuptools and moved the tests out of the package

## [0.0.2] - 2016-07-25

### Added

- Included the README, license, keywords and classifiers in the source distribution manifest

## [0.0.1] - 2016-06-08

### Added

- Initial implementation of the rencode `dumps` and `loads` interface

## Intermediate versions in Git history

The following version numbers appear in `setup.py` between tagged releases.
The links point to the commits that set each version.

- [0.0.3](https://github.com/spapanik/pyrencode/commit/c4a6d70653f5234a025321aaa3247ef43b776c52) (2016-09-25) included `pyrencode.settings`.
- [0.1.0](https://github.com/spapanik/pyrencode/commit/eb52e708c367f339cc75003c3d24a8456135c111) (2018-03-02) followed the addition of the Makefile.
- [0.1.1](https://github.com/spapanik/pyrencode/commit/3ee4dde68812ece17599a1800f3b3fe0904a9dad) (2018-10-06) followed the move to the `src/` layout.
- [0.1.2](https://github.com/spapanik/pyrencode/commit/b541e5614369976a72c414148ef06d94d2d4f08a) (2018-10-06) added the OS-independent classifier.

[Keep a Changelog]: https://keepachangelog.com/en/1.1.0/
[Semantic Versioning]: https://semver.org/spec/v2.0.0.html
[Unreleased]: https://github.com/spapanik/pyrencode/compare/v0.3.0...main
[0.3.0]: https://github.com/spapanik/pyrencode/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/spapanik/pyrencode/compare/v0.1.4...v0.2.0
[0.1.4]: https://github.com/spapanik/pyrencode/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/spapanik/pyrencode/compare/v0.0.5...v0.1.3
[0.0.5]: https://github.com/spapanik/pyrencode/compare/v0.0.4...v0.0.5
[0.0.4]: https://github.com/spapanik/pyrencode/compare/v0.0.2...v0.0.4
[0.0.2]: https://github.com/spapanik/pyrencode/compare/v0.0.1...v0.0.2
[0.0.1]: https://github.com/spapanik/pyrencode/releases/tag/v0.0.1
