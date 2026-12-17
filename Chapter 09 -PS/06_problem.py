from pathlib import Path
# 6. Write a program to mine a log file and find out whether it contains 'python'

with open(Path(__file__).parent / "log.txt") as f:
    content = f.read()

if("python" in content):
    print("Yes python is present in the log")

else:
    print("No python is not present")