import pytest

from stacks.valid_parentheses import is_valid_parentheses


@pytest.mark.parametrize("value", ["", "()", "()[]{}", "{[()]}"])
def test_valid_sequences(value):
    assert is_valid_parentheses(value)


@pytest.mark.parametrize("value", ["(", "([)]", "]", "abc"])
def test_invalid_sequences(value):
    assert not is_valid_parentheses(value)
