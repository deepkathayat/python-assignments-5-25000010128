# Q23: Demonstrate opening a file in append mode ('a')
with open("append_mode.txt", "a", encoding="utf-8") as f:
    f.write("Appended using 'a' mode.\n")
print("Content appended in 'a' mode.")
