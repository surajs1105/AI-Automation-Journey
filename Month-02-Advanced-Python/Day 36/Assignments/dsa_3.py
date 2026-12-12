# DSA 3: Traverse the linked list and print all elements
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


first, second, third = Node(10), Node(20), Node(30)
first.next = second
second.next = third
head = first

current = head
while current is not None:
    print(current.data)
    current = current.next          # move to the next node (without this: infinite loop)

# Compact display
current, parts = head, []
while current:
    parts.append(str(current.data))
    current = current.next
print(" -> ".join(parts) + " -> None")
