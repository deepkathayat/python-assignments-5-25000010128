# Q48: Demonstrate the use of os.path.exists() and os.path.getsize()
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

print(f"Does '{filename}' exist?:", os.path.exists(filename))
if os.path.exists(filename):
    print(f"Size of '{filename}':", os.path.getsize(filename), "bytes")
