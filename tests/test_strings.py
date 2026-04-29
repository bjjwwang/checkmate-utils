from checkmate_utils.strings import reverse_words


def test_reverse_words_basic():
    assert reverse_words("hello world") == "world hello"


def test_reverse_words_collapses_whitespace():
    assert reverse_words("a  b   c") == "c b a"


def test_reverse_words_empty():
    assert reverse_words("") == ""
