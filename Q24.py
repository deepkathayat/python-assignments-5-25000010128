# Q24: Demonstrate opening a file in read and write mode ('r+')
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r+", encoding="utf-8") as f:
    content = f.read()
    print("Existing content:\n" + content)
    f.write("Added via r+ mode.\n")
