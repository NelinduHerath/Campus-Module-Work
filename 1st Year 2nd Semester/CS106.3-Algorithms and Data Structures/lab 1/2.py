
arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print("Original array:", arr)


element = int(input("Enter the element to insert: "))
index = int(input("Enter the index (0-10) at which to insert: "))


if 0 <= index <= len(arr):
    
    arr.insert(index, element)
    print("Updated array:", arr)
else:
    print("Invalid index! Please enter a value between 0 and", len(arr))
