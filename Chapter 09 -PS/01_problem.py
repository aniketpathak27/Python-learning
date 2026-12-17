from pathlib import Path
# 1. Write a program to read the text from a given file ‘poems.txt’ and find out whether it contains the word ‘twinkle’.

f = open(Path(__file__).parent / "poem.txt")
content = f.read()
if("twinkle" in content):
    print("the word twinkle is present in the content")

f.close()
