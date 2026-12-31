import re


def detect_heading(line: str) -> dict[str, str] | None:
    pattern = r"^(\d+)\.\s+(.+)$"

    match = re.match(pattern, line.strip())

    if match:
        return {
            "number": match.group(1),
            "title": match.group(2).strip()
        }

    return None