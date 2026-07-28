from pathlib import Path

file_path = Path("message.txt")

file_path.write_text("வணக்கம் நண்பா!", encoding="utf-8")

print("எழுதப்பட்டது.")
