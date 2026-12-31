from reader.heading_detector import detect_heading


def split_clauses(text: str) -> list[dict]:
    clauses = []
    current_clause = None
    body_lines = []

    for line in text.splitlines():
        heading = detect_heading(line)

        if heading is not None:
            if current_clause is not None:
                current_clause["text"] = "\n".join(body_lines).strip()
                clauses.append(current_clause)

            current_clause = {
                "number": heading["number"],
                "title": heading["title"],
                "text": ""
            }

            body_lines = []

        elif current_clause is not None:
            body_lines.append(line)

    if current_clause is not None:
        current_clause["text"] = "\n".join(body_lines).strip()
        clauses.append(current_clause)

    return clauses