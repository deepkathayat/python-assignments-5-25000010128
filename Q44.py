# Q44: Delete an existing file using the os module
import os

target = "temp_delete.txt"
with open(target, "w", encoding="utf-8") as f:
    f.write("Temporary file.\n")

if os.path.exists(target):
    os.remove(target)
    print(f"Deleted '{target}' successfully.")
