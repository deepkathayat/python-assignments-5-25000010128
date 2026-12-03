# Q38: Read a text file and convert all lowercase letters into uppercase letters in another file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as src, open("uppercase_output.txt", "w", encoding="utf-8") as dst:
    dst.write(src.read().upper())
print("Converted content written to uppercase_output.txt.")
