import heapq

class PriorityQueue:
    def __init__(self):
        self.heap = []

    def insert(self, priority, item):
        heapq.heappush(self.heap, (priority, item))

    def peek(self):
        return self.heap[0] if self.heap else None

    def remove(self):
        return heapq.heappop(self.heap) if self.heap else None

if __name__ == "__main__":
    pq = PriorityQueue()
    pq.insert(3, "Reading")
    pq.insert(1, "Emergency")
    pq.insert(2, "Assignment")
    while pq.heap:
        print(pq.remove())
