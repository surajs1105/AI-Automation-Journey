# Day 28 - DSA revision: Stack (LIFO), Queue (FIFO), Linked List
from collections import deque

# ---- Stack with a list ----
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack pop:", stack.pop())             # 30
print("Stack now:", stack)

# ---- Queue with deque ----
queue = deque()
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue popleft:", queue.popleft())     # 10
print("Queue now:", list(queue))


# ---- Linked list ----
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, data):        # O(1)
        node = Node(data)
        node.next = self.head
        self.head = node

    def insert_end(self, data):              # O(n) without a tail pointer
        node = Node(data)
        if not self.head:
            self.head = node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = node

    def search(self, target):                # O(n)
        cur = self.head
        while cur:
            if cur.data == target:
                return True
            cur = cur.next
        return False

    def display(self):                       # traversal O(n)
        cur = self.head
        while cur:
            print(cur.data, end=" -> ")
            cur = cur.next
        print("None")


ll = LinkedList()
ll.insert_end(20)
ll.insert_end(30)
ll.insert_beginning(10)
ll.display()
print("search 30:", ll.search(30), "| search 99:", ll.search(99))

# ---- Complexity table ----
print("\nOperation                         Complexity")
for op, c in [("Stack push/pop", "O(1)"),
              ("Queue enqueue/dequeue (deque)", "O(1)"),
              ("Linked list traversal", "O(n)"),
              ("Linked list search", "O(n)"),
              ("Linked list insert at beginning", "O(1)")]:
    print(f"{op:<34}{c}")
