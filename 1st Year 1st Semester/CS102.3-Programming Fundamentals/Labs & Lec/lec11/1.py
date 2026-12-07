
marks = []
for i in range(10):
    mark = int(input(f"Enter marks of student {i+1}: "))
    marks.append(mark)
print("\nMarks of 10 students:")
for i in range(10):
    print(f"Student {i+1}: {marks[i]}")
#finding the maximum
#assume first data in the list is the starting maximum
max= marks[0]
i=1
while i<10:
    if marks[i]> max:
        max=marks[i]
    i=i+1
print("max is= ",max)
