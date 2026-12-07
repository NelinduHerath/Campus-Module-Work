student_name=input("Enter Student Name -")
subject=input("Subject Name -")
marks=int(input("Enter marks -" ))
if marks>=75:
    grade="A"

elif marks>=65:
    grade="B"
elif marks>=50:
    grade="C"
elif marks>=35:
    grade="S"
else:
     grade="F"

if marks>=35:
    result="pass"
else:
    result="fail"

print("student name is -",student_name)
print("subject is -",subject)
print("results -",result)
print("your grade is -",grade)

    



