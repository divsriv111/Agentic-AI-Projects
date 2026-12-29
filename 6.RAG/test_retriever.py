from pathlib import Path


def load_documents():
    documents = {}
    folder = Path(__file__).resolve().parent / "knowledge"
    for file in folder.glob("*.txt"):
        documents[file.name] = file.read_text(
            encoding="utf-8"
        )
    return documents


print(load_documents().keys())
