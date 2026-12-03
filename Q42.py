# Q42: Display the name and other available information of a file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    print("File Name:", f.name)
    print("File Mode:", f.mode)
    print("Encoding :", f.encoding)
    print("Closed?  :", f.closed)
    print("Size (bytes):", os.path.getsize(filename))
