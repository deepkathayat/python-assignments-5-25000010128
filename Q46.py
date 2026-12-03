# Q46: Display all filenames present in a specified directory
import os

path = "."
print(f"Files and folders in '{os.path.abspath(path)}':")
for item in os.listdir(path):
    print(" -", item)
