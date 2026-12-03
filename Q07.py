# Q07: Count the total number of lines in a text file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()
print("Total lines:", len(lines))
