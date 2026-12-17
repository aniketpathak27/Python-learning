from pathlib import Path
# 9. Write a program to find out whether a file is identical and matches the content of another  file.

with open(Path(__file__).parent / "this.txt") as f:
    content1 = f.read()

with open(Path(__file__).parent / "this_copy.txt") as f:
    content2 = f.read()

if(content1 == content2):
    print("yes these files are identical")

else:
    print("no these files are not identical")