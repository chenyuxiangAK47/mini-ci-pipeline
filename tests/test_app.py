from src.app import add, is_error


def test_add():
    assert add(1, 2) == 3


def test_is_error():
    assert is_error(500) is True
    assert is_error(404) is False

