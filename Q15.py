# Q15: Append additional text to an existing file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "a", encoding="utf-8") as f:
    f.write("This line was appended to the file.\n")
print("Text appended successfully.")
