from pathlib import Path
# 5. Repeat program 4 for a list of such words to be censored.

words = ["Donkey", "bad", "ganda"]

with open(Path(__file__).parent / "file.txt", "r") as f:
    content = f.read()

for word in words:
    content = content.replace(word, "#" * len(word))

with open(Path(__file__).parent / "file.txt", "w") as f:
    f.write(content)

print("Censored")