from reader.clause_splitter import split_clauses


def test_split_two_clauses():
    text = (
        "1. Parties\n"
        "Acme and Beta.\n\n"
        "2. Payment\n"
        "Pay within 30 days."
    )

    clauses = split_clauses(text)

    assert len(clauses) == 2

    assert clauses[0]["number"] == "1"
    assert clauses[0]["title"] == "Parties"
    assert clauses[0]["text"] == "Acme and Beta."

    assert clauses[1]["number"] == "2"
    assert clauses[1]["title"] == "Payment"
    assert clauses[1]["text"] == "Pay within 30 days."

def test_split_empty_text():
    clauses = split_clauses("")

    assert clauses == []

def test_split_multiline_clause():
    text = (
        "1. Payment\n"
        "The customer pays USD 25,000.\n"
        "Payment is due within 30 days."
    )

    clauses = split_clauses(text)

    assert len(clauses) == 1

    assert clauses[0]["text"] == (
        "The customer pays USD 25,000.\n"
        "Payment is due within 30 days."
    )

def test_split_text_without_headings():
    text = "This agreement contains no numbered headings."

    clauses = split_clauses(text)

    assert clauses == []