# Q36: Find the longest word in a text file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    words = f.read().split()

if words:
    longest = max(words, key=len)
    print(f"Longest word: '{longest}' (Length: {len(longest)})")
