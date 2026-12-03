# Q20: Store the first 100 natural numbers in a text file
with open("numbers_1_to_100.txt", "w", encoding="utf-8") as f:
    for i in range(1, 101):
        f.write(f"{i}\n")
print("Numbers 1 to 100 stored in numbers_1_to_100.txt.")
