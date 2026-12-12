# Day 36 - Linked list vs array: insert at beginning, access by position
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build(values):
    head = None
    for v in reversed(values):
        node = Node(v)
        node.next = head
        head = node
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.data)
        head = head.next
    return out


values = [20, 30, 40]

# Linked list: insert at beginning = 2 pointer updates, O(1)
head = build(values)
new = Node(10)
new.next = head
head = new
print("Linked list after insert at beginning:", to_list(head), "(2 pointer changes)")

# Array: insert at beginning = shift every element right, O(n)
arr = values[:]
shifts = len(arr)
arr.insert(0, 10)
print("Array after insert at beginning      :", arr, f"({shifts} elements shifted)")

# Access by position: array O(1), linked list O(n)
def node_at(head, position):
    hops, cur = 0, head
    while hops < position:
        cur = cur.next
        hops += 1
    return cur.data, hops


data, hops = node_at(head, 3)
print(f"Linked list: element at position 3 = {data}, reached after {hops} hops")
print(f"Array      : element at position 3 = {arr[3]}, reached directly")
