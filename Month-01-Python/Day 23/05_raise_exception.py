# Day 23 - Raising exceptions using raise
# Input 150 -> ValueError: Marks must be between 0 and 100
marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    raise ValueError("Marks must be between 0 and 100")

print("Marks:", marks)
