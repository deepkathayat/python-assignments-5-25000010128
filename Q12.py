# Q12: Write five student names into a text file
students = ["Neha", "Aarav", "Priya", "Rohan", "Ananya"]
with open("students.txt", "w", encoding="utf-8") as f:
    for name in students:
        f.write(name + "\n")
print("Five student names written to students.txt.")
