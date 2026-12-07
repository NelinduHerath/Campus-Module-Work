num_students = int(input("Enter number of students: "))

    records = []

    for i in range(num_students):
        print()
        student_id = input("Enter student ID: ").strip()
        student_name = input("Enter student name: ").strip()
        class_name = input("Enter class name: ").strip()
        total_days = int(input("Enter total school days: "))
        attended_days = int(input("Enter attended days: "))

        percentage = (attended_days / total_days) * 100

        if percentage >= 80.0:
            status = "Eligible"
        else:
            status = "Not Eligible"

        records.append({
            "Student_ID": student_id,
            "Student_Name": student_name,
            "Class_Name": class_name,
            "Total_Days": total_days,
            "Attended_Days": attended_days,
            "Attendance_Percentage": round(percentage, 1),
            "Status": status
        })

    file_name = "attendance_records.csv"
    fieldnames = [
        "Student_ID", "Student_Name", "Class_Name",
        "Total_Days", "Attended_Days", "Attendance_Percentage", "Status"
    ]

    with open(file_name, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(record)

    print("\nAttendance records saved successfully.\n")

    print("Saved Attendance Records:")
    with open(file_name, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            print(",".join(row))
    