# Q30: Demonstrate the use of close() and check whether a file is closed
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

f = open(filename, "r", encoding="utf-8")
print("Is file closed before close()?:", f.closed)
f.close()
print("Is file closed after close()? :", f.closed)
