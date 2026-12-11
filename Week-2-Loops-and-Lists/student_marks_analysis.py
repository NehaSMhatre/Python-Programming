
# Task 2: Student Marks Analysis

names = []
marks = []

for i in range(10):
    name = input(f"Enter name of student {i + 1}: ")
    score = float(input(f"Enter marks of {name}: "))

    names.append(name)
    marks.append(score)

average = sum(marks) / len(marks)
highest = max(marks)
lowest = min(marks)

print("\n--- Student Marks Analysis ---")
print("Class Average:", round(average, 2))

print("\nTopper(s):")
for i in range(10):
    if marks[i] == highest:
        print(names[i], "-", marks[i])

print("\nLowest Scorer(s):")
for i in range(10):
    if marks[i] == lowest:
        print(names[i], "-", marks[i])

above_average = sum(1 for score in marks if score > average)

print("\nStudents scoring above average:", above_average)
