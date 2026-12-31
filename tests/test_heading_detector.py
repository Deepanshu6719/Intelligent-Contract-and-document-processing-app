from reader.heading_detector import detect_heading


def test_detect_heading():
    result = detect_heading("1. Parties")

    assert result == {"number": "1", "title": "Parties"}


def test_ignore_normal_sentence():
    result = detect_heading("The customer pays within 30 days.")

    assert result is None


def test_ignore_clause_reference():
    result = detect_heading("See clause 4. for details.")

    assert result is None
