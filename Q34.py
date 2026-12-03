# Q34: Count the occurrences of a particular word in a text file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

target = input("Enter word to count: ").lower()
with open(filename, "r", encoding="utf-8") as f:
    words = [w.strip(".,!?;:") for w in f.read().lower().split()]
print(f"Occurrences of '{target}':", words.count(target))
