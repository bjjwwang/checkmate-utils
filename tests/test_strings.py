from checkmate_utils.strings import reverse_words


def test_reverse_words_basic():
    assert reverse_words("hello world") == "world hello"


def test_reverse_words_collapses_whitespace():
    assert reverse_words("a  b   c") == "c b a"


def test_reverse_words_empty():
    assert reverse_words("") == ""


from checkmate_utils.strings import is_palindrome


def test_is_palindrome_simple():
    assert is_palindrome("racecar")


def test_is_palindrome_with_punctuation():
    assert is_palindrome("A man, a plan, a canal: Panama")


def test_is_palindrome_negative():
    assert not is_palindrome("hello")
