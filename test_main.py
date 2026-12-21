"""Gate checks for the dad text: length, single line, non-empty."""

import main


def test_text_fits_the_gate():
    text = main.render()
    assert 1 <= len(text) <= 160


def test_text_is_one_line():
    assert "\n" not in main.render()


def test_text_is_not_blank():
    assert main.render().strip()


def test_text_reads_like_a_dad():
    text = main.render().lower()
    assert "leftovers" in text
    assert "brother" in text
