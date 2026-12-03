# Q49: Rename a text file and then display its contents
import os

old_name = "before_rename.txt"
new_name = "after_rename.txt"

with open(old_name, "w", encoding="utf-8") as f:
    f.write("Hello! This file was renamed and then read.\n")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)
with open(new_name, "r", encoding="utf-8") as f:
    print(f"Contents of '{new_name}':\n" + f.read())
