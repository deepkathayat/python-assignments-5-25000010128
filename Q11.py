# Q11: Create a new text file and write a welcome message into it
with open("welcome.txt", "w", encoding="utf-8") as f:
    f.write("Welcome to Python File Handling!\n")
print("welcome.txt created successfully.")
