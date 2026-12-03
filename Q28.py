# Q28: Change the file pointer position using seek()
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    f.seek(7)
    print("Pointer moved to:", f.tell())
    print("Next 11 characters:", f.read(11))
