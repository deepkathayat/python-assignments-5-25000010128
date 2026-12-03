# Q17: Copy the contents of one text file into another file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as src, open("copy_sample.txt", "w", encoding="utf-8") as dst:
    dst.write(src.read())
print("File copied to copy_sample.txt.")
