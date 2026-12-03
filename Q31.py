# Q31: Count the number of vowels in a text file
import os

filename = "sample.txt"
if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python Programming Assignment 5\nFile Handling in Python is easy.\nPractice makes perfect! 123\n")

with open(filename, "r", encoding="utf-8") as f:
    text = f.read().lower()
vowel_count = sum(1 for ch in text if ch in "aeiou")
print("Number of vowels in file:", vowel_count)
