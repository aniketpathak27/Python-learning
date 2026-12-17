from pathlib import Path
# 8. Write a program to make a copy of a text file “this.txt”

with open(Path(__file__).parent / "this.txt") as f:
    content = f.read()

with open(Path(__file__).parent / "this_copy.txt", "w") as f:
    f.write(content)