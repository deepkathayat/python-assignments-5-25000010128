# Q25: Demonstrate opening a file in write and read mode ('w+')
with open("wplus_demo.txt", "w+", encoding="utf-8") as f:
    f.write("Hello from w+ mode!\n")
    f.seek(0)
    print("Read back from w+ mode:", f.read())
