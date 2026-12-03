# Q02: Read the entire contents of a file using the read() function
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

f = open(filename, "r", encoding="utf-8")
content = f.read()
print(content)
f.close()
