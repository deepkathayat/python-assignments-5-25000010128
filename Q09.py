# Q09: Display only those lines of a file that contain a particular word
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

word = input("Enter word to search: ")
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        if word.lower() in line.lower():
            print(line, end="")
