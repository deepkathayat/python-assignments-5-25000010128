# Q04: Read a file line by line using the readline() function
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    line = f.readline()
    while line:
        print(line, end="")
        line = f.readline()
