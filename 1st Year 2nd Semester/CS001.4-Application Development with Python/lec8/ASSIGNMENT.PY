def calculate_fine(late_days):
    if late_days == 0:
        return 0
    elif late_days <= 5:
        return late_days * 20
    elif late_days <= 10:
        return late_days * 50
    else:
        return late_days * 100


def get_return_status(late_days):
    return "Returned On Time" if late_days == 0 else "Late Return"


def get_fine_category(fine_amount):
    if fine_amount == 0:
        return "No Fine"
    elif fine_amount <= 250:
        return "Low Fine"
    elif fine_amount <= 750:
        return "Medium Fine"
    else:
        return "High Fine"


def main():
    records = []
    n = int(input("Enter number of borrowing records: "))

    for _ in range(n):
        student_id = input("Enter student ID: ")
        student_name = input("Enter student name: ")
        book_title = input("Enter book title: ")
        borrowed_days = int(input("Enter borrowed days: "))
        allowed_days = int(input("Enter allowed days: "))

        late_days = borrowed_days - allowed_days
        if late_days < 0:
            late_days = 0

        fine_amount = calculate_fine(late_days)
        return_status = get_return_status(late_days)
        fine_category = get_fine_category(fine_amount)

        records.append(f"{student_id},{student_name},{book_title},{borrowed_days},"
                        f"{allowed_days},{late_days},{fine_amount},{return_status},{fine_category}")

    with open("library_borrowing_records.txt", "w") as file:
        file.write("Student_ID,Student_Name,Book_Title,Borrowed_Days,Allowed_Days,"
                    "Late_Days,Fine_Amount,Return_Status,Fine_Category\n")
        for record in records:
            file.write(record + "\n")

    print("\nLibrary borrowing records saved successfully.")

    print("\nSaved Library Borrowing Records:")
    with open("library_borrowing_records.txt", "r") as file:
        for line in file:
            print(line.strip())

