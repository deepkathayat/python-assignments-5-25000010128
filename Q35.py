# Q35: Search for a specific word in a file and display whether it exists
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

target = input("Enter word to search: ").lower()
with open(filename, "r", encoding="utf-8") as f:
    content = f.read().lower()

if target in content:
    print(f"The word '{target}' exists in the file.")
else:
    print(f"The word '{target}' does NOT exist in the file.")
