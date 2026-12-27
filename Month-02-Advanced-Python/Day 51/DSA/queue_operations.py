from collections import deque

queue = deque()

while True:
    print("\n1.Enqueue  2.Dequeue  3.Front  4.Display  5.Exit")
    choice = input("Choice: ")
    if choice == "1":
        queue.append(input("Value: "))
    elif choice == "2":
        print("Removed:", queue.popleft() if queue else "Queue Underflow")
    elif choice == "3":
        print("Front:", queue[0] if queue else "Queue is empty")
    elif choice == "4":
        print("Front ->", list(queue), "<- Rear")
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
