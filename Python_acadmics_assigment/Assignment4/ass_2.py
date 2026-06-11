from pathlib import Path

source_file = Path('source.txt')
target_file = Path('target.txt')

target_file.write_text(target_file.read_text() + source_file.read_text())

print("Contents appended successfully.")