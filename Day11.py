import csv

# Step 1: Create student.csv and store details of 10 students
students = [
    [1, "Anirban", 85, 90, 88, 92],
    [2, "Rahul", 78, 82, 80, 75],
    [3, "Priya", 91, 89, 94, 90],
    [4, "Amit", 70, 72, 68, 74],
    [5, "Sneha", 88, 85, 87, 90],
    [6, "Rohan", 76, 79, 81, 78],
    [7, "Neha", 95, 92, 96, 94],
    [8, "Arjun", 83, 80, 85, 82],
    [9, "Pooja", 89, 91, 88, 90],
    [10, "Karan", 72, 75, 70, 73]
]

with open("student.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["RollNo", "Name", "Subject1", "Subject2", "Subject3", "Subject4"])
    writer.writerows(students)

print("student.csv file created successfully.\n")

# Step 2: Read CSV file and display all student records
print("Student Records:")
with open("student.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Step 3: Find the student with highest marks
highest_student = None
highest_total = 0

with open("student.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total = (int(row["Subject1"]) +
                 int(row["Subject2"]) +
                 int(row["Subject3"]) +
                 int(row["Subject4"]))

        if total > highest_total:
            highest_total = total
            highest_student = row["Name"]

print("\nStudent with Highest Marks:")
print("Name:", highest_student)
print("Total Marks:", highest_total)

# Step 4: Calculate and display average marks of all students
total_marks_all = 0
student_count = 0

with open("student.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total = (int(row["Subject1"]) +
                 int(row["Subject2"]) +
                 int(row["Subject3"]) +
                 int(row["Subject4"]))

        average = total / 4
        total_marks_all += average
        student_count += 1

overall_average = total_marks_all / student_count

print("\nAverage Marks of All Students:")
print(f"{overall_average:.2f}")