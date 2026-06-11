from pathlib import Path

file = Path("file_name.txt")
read = file.read_text()
print(read)