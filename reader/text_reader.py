from pathlib import Path 

def read_text_document(file_path:str|Path)-> str:
    path=Path(file_path)
    content=path.read_text(encoding="utf-8")
    return content