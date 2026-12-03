# Q27: Display the current file pointer position using tell()
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    print("Initial pointer position:", f.tell())
    f.read(10)
    print("Pointer position after reading 10 chars:", f.tell())
