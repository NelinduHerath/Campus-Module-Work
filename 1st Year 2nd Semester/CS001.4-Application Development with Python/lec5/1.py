n = int(input("Enter number of students: "))

file = open("training_student_records.txt", "w")
file.write("Student_Name,Course_Name,Course_Fee,Theory_Marks,Practical_Marks,Assignment_Marks,Attendance,Final_Marks,Grade,Result,Paid_Amount,Balance,Payment_Status\n")

for i in range(n):
    name = input("Enter student name: ")
    course = input("Enter course name: ")
    theory = float(input("Enter theory marks: "))
    practical = float(input("Enter practical marks: "))
    assignment = float(input("Enter assignment marks: "))
    attendance = float(input("Enter attendance percentage: "))
    paid = float(input("Enter paid amount: "))

    if course == "Python":
        fee = 35000
    elif course == "Web":
        fee = 40000
    elif course == "DataScience":
        fee = 45000
    else:
        fee = 0

    final_marks = theory * 0.4 + practical * 0.4 + assignment * 0.2
    final_marks = round(final_marks, 1)

    if final_marks >= 85:
        grade = "A+"
    elif final_marks >= 75:
        grade = "A"
    elif final_marks >= 65:
        grade = "B"
    elif final_marks >= 50:
        grade = "C"
    else:
        grade = "F"

    if final_marks >= 50 and practical >= 50 and attendance >= 80:
        result = "Pass"
    else:
        result = "Repeat"

    balance = fee - paid

    if balance == 0:
        payment_status = "Fully Paid"
    elif balance > 0:
        payment_status = "Pending"
    else:
        payment_status = "Overpaid"

    file.write(name + "," + course + "," + str(fee) + "," + str(theory) + "," +
               str(practical) + "," + str(assignment) + "," + str(attendance) + "," +
               str(final_marks) + "," + grade + "," + result + "," + str(paid) + "," +
               str(balance) + "," + payment_status + "\n")

file.close()

print("\nStudent records saved successfully.\n")

file = open("training_student_records.txt", "r")
lines = file.readlines()
file.close()

print("Saved Student Records:")

total_students = 0
passed_students = 0
repeat_students = 0
highest_marks = 0
total_marks = 0
pending_balance = 0

for line in lines[1:]:
    print(line.strip())

    parts = line.strip().split(",")
    final_marks = float(parts[7])
    result = parts[9]
    balance = float(parts[11])

    total_students = total_students + 1
    total_marks = total_marks + final_marks

    if result == "Pass":
        passed_students = passed_students + 1
    else:
        repeat_students = repeat_students + 1

    if final_marks > highest_marks:
        highest_marks = final_marks

    if balance > 0:
        pending_balance = pending_balance + balance

average_marks = round(total_marks / total_students, 1)

print("\nFinal Summary:")
print("Total Students:", total_students)
print("Passed Students:", passed_students)
print("Repeat Students:", repeat_students)
print("Highest Final Marks:", highest_marks)
print("Average Final Marks:", average_marks)
print("Total Pending Balance:", pending_balance)