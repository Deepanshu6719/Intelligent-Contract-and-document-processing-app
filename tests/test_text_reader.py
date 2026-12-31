import pytest

from reader.text_reader import read_text_document


def test_read_text_document(tmp_path):
    file_path = tmp_path / "sample_contract.txt"
    original_text = "1. Parties\nAcme Ltd and Beta Ltd."

    file_path.write_text(original_text, encoding="utf-8")

    result = read_text_document(file_path)

    assert result == original_text


def test_read_missing_document(tmp_path):
    file_path = tmp_path / "missing_contract.txt"

    with pytest.raises(FileNotFoundError):
        read_text_document(file_path)
