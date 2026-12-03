# Q29: Read a file from a specified file pointer position
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

pos = int(input("Enter starting byte/character position: "))
with open(filename, "r", encoding="utf-8") as f:
    f.seek(pos)
    print("Content from position", pos, ":\n" + f.read())
