# DSA 3: Circular vs normal singly linked list
#
# | Feature                | Normal singly list         | Circular singly list              |
# |------------------------|----------------------------|-----------------------------------|
# | Last node's next       | None (NULL)                | The first node (head)             |
# | End of list detected by| current is None            | current is head (back at start)   |
# | Plain `while current`  | Terminates                 | Infinite loop!                    |
# | Reaching any node      | Only from the head onward  | From ANY node you can reach all   |
# | Typical use            | General sequences          | Round-robin scheduling, playlists |

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def make(values, circular):
    nodes = [Node(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if circular:
        nodes[-1].next = nodes[0]
    return nodes


normal = make([1, 2, 3], circular=False)
circle = make([1, 2, 3], circular=True)

print("normal last.next:", normal[-1].next)
print("circular last.next:", circle[-1].next.data, "(head)")

# Starting from the LAST node of a circular list we can still visit everything
cur, seen = circle[-1], []
for _ in range(3):
    cur = cur.next
    seen.append(cur.data)
print("Starting at the last node, next 3 steps visit:", seen)
