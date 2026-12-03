# Q26: Demonstrate opening a file in append and read mode ('a+')
with open("aplus_demo.txt", "a+", encoding="utf-8") as f:
    f.write("Appended line in a+ mode.\n")
    f.seek(0)
    print("File contents:\n" + f.read())
