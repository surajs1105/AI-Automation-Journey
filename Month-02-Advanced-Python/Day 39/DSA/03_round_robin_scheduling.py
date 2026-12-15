# Day 39 - Application: round-robin scheduling uses a circular list
# Each process gets a fixed time slice, then the CPU moves to the next one, wrapping around.
class Node:
    def __init__(self, name, remaining):
        self.name = name
        self.remaining = remaining
        self.next = None


processes = [("P1", 5), ("P2", 3), ("P3", 7)]
head = tail = None
for name, burst in processes:
    node = Node(name, burst)
    if head is None:
        head = tail = node
    else:
        tail.next = node
        tail = node
tail.next = head                               # circular

TIME_SLICE = 2
current, clock = head, 0
alive = len(processes)
while alive:
    if current.remaining > 0:
        run = min(TIME_SLICE, current.remaining)
        current.remaining -= run
        clock += run
        status = "finished" if current.remaining == 0 else f"{current.remaining} left"
        print(f"t={clock:<3} {current.name} ran {run} unit(s) -> {status}")
        if current.remaining == 0:
            alive -= 1
    current = current.next                     # wraps around automatically
