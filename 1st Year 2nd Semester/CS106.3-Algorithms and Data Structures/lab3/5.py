queue = []


n = int(input("Enter number of elements: "))


for i in range(n):
    value = int(input("Enter value: "))
    queue.append(value)

print("\nQueue:", queue)



removed = queue.pop(0)
print("\nDequeued element:", removed)


print("Updated queue:", queue)


print("Front element:", queue[0])