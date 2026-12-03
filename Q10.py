# Q10: Display the contents of a file in reverse order of lines
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in reversed(lines):
    print(line, end="")
