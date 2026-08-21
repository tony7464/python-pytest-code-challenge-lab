import pytest
from palindrome import longest_palindromic_substring


@pytest.mark.parametrize("text, options", [
    ("babad", ["bab", "aba"]),
    ("cbbd", ["bb"]),
    ("a", ["a"]),
    ("ac", ["a", "c"]),
    ("racecar", ["racecar"]),
])
def test_basic_cases(text, options):
    result = longest_palindromic_substring(text)
    assert result in options


@pytest.mark.parametrize("text, options", [
    ("", [""]),
    ("z", ["z"]),
    ("abc", ["a", "b", "c"]),
    ("aaaa", ["aaaa"]),
    ("12321", ["12321"]),
    ("a" * 1000, ["a" * 1000]),
])
def test_edge_cases(text, options):
    result = longest_palindromic_substring(text)
    assert result in options


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        longest_palindromic_substring(None)
