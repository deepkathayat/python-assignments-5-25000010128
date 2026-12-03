# Q50: Create a text file, write data into it, read its contents, close it, and finally delete it
import os

fname = "lifecycle_demo.txt"

# Create and write
f = open(fname, "w", encoding="utf-8")
f.write("Demonstrating complete file lifecycle in Python.\n")
f.close()

# Read
f = open(fname, "r", encoding="utf-8")
print("Read content:", f.read().strip())
f.close()

# Delete
os.remove(fname)
print(f"'{fname}' deleted. Exists now?:", os.path.exists(fname))
