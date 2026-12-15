# DSA 2: Traversal without creating an infinite loop
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build_circular(values):
    if not values:
        return None
    head = Node(values[0])
    tail = head
    for v in values[1:]:
        tail.next = Node(v)
        tail = tail.next
    tail.next = head
    return head


def traverse(head):
    if head is None:
        return []
    visited, current = [], head
    while True:
        visited.append(current.data)
        current = current.next
        if current is head:            # stop when we are back at the starting node
            break
    return visited


print(traverse(build_circular([10, 20, 30, 40])))
print(traverse(build_circular([7])))
print(traverse(build_circular([])))

# Why a plain `while current is not None` would loop forever:
# no node ever has next = None, so the condition is always true.
