from utils import clamp, chunk, slugify


def test_clamp_within_range():
    assert clamp(5, 0, 10) == 5


def test_clamp_below_min():
    assert clamp(-3, 0, 10) == 0


def test_clamp_above_max():
    assert clamp(15, 0, 10) == 10


def test_chunk_even():
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_chunk_remainder():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_chunk_empty():
    assert chunk([], 3) == []


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_special_chars():
    assert slugify("Café & Bar!") == "caf-bar"


def test_slugify_extra_spaces():
    assert slugify("  multiple   spaces  ") == "multiple-spaces"


def test_slugify_leading_trailing_punctuation():
    assert slugify("!hello world!") == "hello-world"
