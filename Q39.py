# Q39: Read a file and write its contents into another file in reverse character order
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as src, open("reversed_output.txt", "w", encoding="utf-8") as dst:
    dst.write(src.read()[::-1])
print("Reversed character content written to reversed_output.txt.")
