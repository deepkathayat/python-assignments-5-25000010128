# Q16: Demonstrate the difference between write mode ('w') and append mode ('a')
with open("mode_demo.txt", "w", encoding="utf-8") as f:
    f.write("First line (write mode).\n")

with open("mode_demo.txt", "w", encoding="utf-8") as f:
    f.write("Overwritten content (write mode replaces previous content).\n")

with open("mode_demo.txt", "a", encoding="utf-8") as f:
    f.write("Appended line (append mode keeps previous content).\n")

with open("mode_demo.txt", "r", encoding="utf-8") as f:
    print(f.read())
