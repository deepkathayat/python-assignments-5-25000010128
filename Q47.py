# Q47: Check whether a specified path represents a file or directory
import os

path = input("Enter a path to check: ")
if os.path.isfile(path):
    print(f"'{path}' is a File.")
elif os.path.isdir(path):
    print(f"'{path}' is a Directory.")
else:
    print(f"'{path}' does not exist.")
