# Q41: Check whether a specified file exists using standard file-related functions
import os

fname = input("Enter filename to check: ")
if os.path.exists(fname):
    print(f"'{fname}' exists.")
else:
    print(f"'{fname}' does not exist.")
