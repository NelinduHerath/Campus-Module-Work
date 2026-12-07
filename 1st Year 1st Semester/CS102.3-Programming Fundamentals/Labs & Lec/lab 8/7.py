
students = ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona"]


name = input("Enter a student name: ")

if name.lower() in [student.lower() for student in students]:
    
    print("Student Present")
else:
    
    print("Student Not Found")