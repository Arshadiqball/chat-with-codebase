"""Find the function in a codebase that matches a question."""
from __future__ import annotations
import re

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 2}

class CodeChat:
    def __init__(self) -> None:
        self.symbols: list[dict] = []
    def add(self, name: str, path: str, line: int, doc: str) -> None:
        symbol = str(name).strip()
        file_path = str(path).strip()
        if not symbol or not file_path or line < 1 or not str(doc).strip():
            raise ValueError("name, path, line, and doc required")
        if any(item["name"] == symbol and item["path"] == file_path for item in self.symbols):
            raise ValueError("symbol already indexed")
        self.symbols.append({"name": symbol, "path": file_path, "line": line, "doc": doc.strip()})
    def ask(self, question: str) -> dict:
        query = words(question)
        if not query:
            raise ValueError("question required")
        best = None
        for item in self.symbols:
            score = len(query & words(item["name"] + " " + item["doc"]))
            if score and (best is None or score > best[0]):
                best = (score, item)
        if best is None:
            raise LookupError("no symbol matches")
        return dict(best[1])

def main() -> None:
    code = CodeChat()
    code.add("score", "app.py", 12, "Score a document against the user query.")
    print(code.ask("Where is document scoring?"))

if __name__ == "__main__":
    main()
