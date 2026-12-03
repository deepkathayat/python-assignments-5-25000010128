# Q37: Read a file and display only those lines that start with a particular character
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

ch = input("Enter starting character: ")
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith(ch):
            print(line, end="")
