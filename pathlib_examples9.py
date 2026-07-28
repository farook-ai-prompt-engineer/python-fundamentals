from pathlib import Path

file_path = Path("message.txt")

content = file_path.read_text(encoding="utf-8")

print(content)
