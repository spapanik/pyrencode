import pytest

from pyrencode import dumps, loads
from pyrencode.decode import Decoder


@pytest.mark.parametrize(
    ("encoded", "error"),
    [
        (b"0", "subsection not found"),
        (b"\x000", "extra data"),
        (b"\xf0", "string of length 0"),
        (b"-1", "unknown type byte"),
        (b"=-0\x7f", "negative zero in int"),
        (b"=01\x7f", "leading zero in int"),
        (
            b"=1000000000000000000000000000000000000000000000000000000000000000\x7f",
            "int exceeds maximum length",
        ),
        (b"01:1", "leading zero in string length"),
    ],
)
def test_value_error(encoded: bytes, error: str) -> None:
    with pytest.raises(ValueError, match=error):
        Decoder.decode(encoded)


@pytest.mark.parametrize(
    "encoded",
    [
        dumps(44),
        dumps(200),
        dumps(2**15),
        dumps(2**31),
        dumps(1.5, float_bits=32),
        dumps(1.5, float_bits=64),
    ],
)
def test_truncated_number(encoded: bytes) -> None:
    with pytest.raises(ValueError, match="unpack"):
        loads(encoded[:-1])
