
students = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Franklin"]

print("a)")
for name in students:
    print(name)


print("\nb)")
for idx, name in enumerate(students, start=1):
    print(f"{idx}. {name}")

count = 0
for name in students:
    if len(name) > 4:
        count += 1
print(f"\nc) Number of names with more than 4 characters: {count}")