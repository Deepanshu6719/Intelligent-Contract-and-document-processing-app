from reader.clause_counter import count_clauses
from reader.text_reader import read_text_document


def test_count_two_clauses():
    text = "1. Parties\nAcme and Beta.\n2. Payment\nPay within 30 days."
    result = count_clauses(text)
    assert result == 2


def test_count_empty_text():
    result = count_clauses("")
    assert result == 0


def test_sample_nda_has_six_clauses():
    text = read_text_document("data/samples/sample_nda.txt")
    result = count_clauses(text)
    assert result == 6
