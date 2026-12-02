# Chat with Codebase

Chat with a codebase. Index functions and ask where something lives. The answer is a file and a line.

People look this up as `chat with codebase github` when they want source code they can run, read, and change.

## Features

- Index a function name, file, line, and docstring.
- Search matches the name and the docstring.
- The hit includes file and line.
- Duplicate function names in the same file are rejected.

## Quick start

```bash
python chat_with_codebase.py
python test_chat_with_codebase.py
```

## Example

```python
from chat_with_codebase import CodeChat
code = CodeChat()
code.add("score", "app.py", 10, "Score a document against a query.")
print(code.ask("Where do we score a document?"))
```

## How it fits together

Walk your repo and call add() for each function. ask() returns the best match. It does not call a model.

## Limits

The index is only what you add. Private symbols you skip stay out of the answers.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
