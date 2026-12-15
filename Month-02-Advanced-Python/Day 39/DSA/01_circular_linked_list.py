# Day 39 - GATE: circular singly linked list (last node points back to the first)
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third
third.next = first              # closes the circle instead of pointing to None

# Fixed number of iterations (the lesson's way to avoid an infinite loop)
current = first
for _ in range(3):
    print(current.data)
    current = current.next

print("After 3 steps we are back at the first node:", current is first)
print("third.next.data:", third.next.data)
