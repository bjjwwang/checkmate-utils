import pytest

from checkmate_utils.safe_math import safe_modulo


def test_safe_modulo_basic():
    assert safe_modulo(10, 3) == 1


def test_safe_modulo_zero_raises():
    with pytest.raises(ValueError):
        safe_modulo(10, 0)


from checkmate_utils.safe_math import safe_divide


def test_safe_divide_basic():
    assert safe_divide(10, 2) == 5.0


def test_safe_divide_zero_does_not_raise():
    # Should not raise.
    safe_divide(10, 0)
