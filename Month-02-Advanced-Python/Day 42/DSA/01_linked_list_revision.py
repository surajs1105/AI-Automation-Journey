# Day 42 - GATE revision: singly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third

current = first
while current:
    print(current.data)
    current = current.next

# Complexity reminders (singly linked list):
#   access by index O(n) | search O(n) | insert/delete at beginning O(1)
#   insert after a KNOWN node O(1) (finding it may take O(n)) | insert at end O(n) without tail
