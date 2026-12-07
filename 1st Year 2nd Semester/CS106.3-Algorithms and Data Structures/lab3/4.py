queue = []

queue.append(10)
print("Queue after enqueue 10:", queue)

queue.append(20)
print("Queue after enqueue 20:", queue)

queue.append(30)
print("Queue after enqueue 30:", queue)

queue.append(40)
print("Queue after enqueue 40:", queue)

queue.append(50)
print("Queue after enqueue 50:", queue)


removed = queue.pop(0)
print("\nDequeued element:", removed)


print("Updated queue:", queue)


print("Front element:", queue[0])