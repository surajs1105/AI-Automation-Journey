# Day 39 - Safe traversal: stop when the pointer returns to the starting node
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
    tail.next = head            # close the circle
    return head


def traverse(head):
    if head is None:
        print("Empty list")
        return 0
    current, count = head, 0
    while True:                 # do-while style: visit first, then check
        print(current.data, end=" -> ")
        count += 1
        current = current.next
        if current is head:     # back at the start: stop
            break
    print("(back to", head.data, ")")
    return count


print("Visited:", traverse(build_circular([10, 20, 30, 40])))
print("Visited:", traverse(build_circular([99])))      # single node points to itself
print("Visited:", traverse(build_circular([])))        # empty list
