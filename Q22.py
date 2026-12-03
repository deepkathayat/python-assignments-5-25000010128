# Q22: Demonstrate opening a file in write mode ('w')
with open("write_mode.txt", "w", encoding="utf-8") as f:
    f.write("Written using 'w' mode.\n")
print("File created/overwritten in 'w' mode.")
