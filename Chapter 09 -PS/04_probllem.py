from pathlib import Path
''' 4. A file contains a word “Donkey” multiple times. You need to write a program which replaces this word with ##### by updating the same file.
'''
word = "Donkey"

with open(Path(__file__).parent / "file.txt", "r") as f:
    content = f.read()

contentNew = content.replace(word, "#####")

with open(Path(__file__).parent / "file.txt", "w") as f:
    f.write(contentNew)