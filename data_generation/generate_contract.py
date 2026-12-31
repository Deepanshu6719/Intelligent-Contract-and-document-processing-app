from pathlib import Path

from reader.text_reader import read_text_document


def generate_contract(
    template_path: str | Path,
    values: dict[str, str | int]
) -> str:
    template_text = read_text_document(template_path)

    completed_text = template_text.format(**values)

    return completed_text


def save_contract(
    output_path: str | Path,
    contract_text: str
) -> None:
    path = Path(output_path)

    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(contract_text, encoding="utf-8")