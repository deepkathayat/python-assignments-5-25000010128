# Q33: Count the number of digits and special characters in a text file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read()

digits = sum(1 for ch in text if ch.isdigit())
special = sum(1 for ch in text if not ch.isalnum() and not ch.isspace())
print("Digits:", digits)
print("Special characters:", special)
