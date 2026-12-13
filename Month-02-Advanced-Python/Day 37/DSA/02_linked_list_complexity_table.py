# Day 37 - GATE complexity table, verified by counting node steps
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build(n):
    head = None
    for v in range(n, 0, -1):
        node = Node(v)
        node.next = head
        head = node
    return head


def steps_insert_beginning(head):
    return 2                                   # two pointer updates


def steps_delete_beginning(head):
    return 1                                   # one pointer update


def steps_insert_end(head):
    hops, cur = 0, head
    while cur.next:
        cur = cur.next
        hops += 1
    return hops + 1                            # hops to the last node + link


def steps_delete_end(head):
    hops, cur = 0, head
    while cur.next.next:
        cur = cur.next
        hops += 1
    return hops + 1


def steps_search(head, target):
    visited, cur = 0, head
    while cur:
        visited += 1
        if cur.data == target:
            break
        cur = cur.next
    return visited


print(f"{'n':<8}{'ins begin':<11}{'del begin':<11}{'ins end':<10}{'del end':<10}{'search last'}")
for n in (10, 100, 1000):
    h = build(n)
    print(f"{n:<8}{steps_insert_beginning(h):<11}{steps_delete_beginning(h):<11}"
          f"{steps_insert_end(h):<10}{steps_delete_end(h):<10}{steps_search(h, n)}")

print("\nO(1): insert/delete at beginning | O(n): insert/delete at end (no tail), search, access")
print("Tip: inserting after a node you already hold is O(1); FINDING that node costs O(n).")
