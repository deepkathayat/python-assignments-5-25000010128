# Q13: Write multiple lines into a file using the writelines() function
lines = [
    "Line 1: Python is interpreted.\n",
    "Line 2: Python supports OOP.\n",
    "Line 3: Python has a rich standard library.\n"
]
with open("multiline.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)
print("Multiple lines written using writelines().")
