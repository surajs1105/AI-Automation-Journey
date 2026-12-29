import heapq

pq = []
heapq.heappush(pq, (3, "Reading"))
heapq.heappush(pq, (1, "Emergency"))
heapq.heappush(pq, (2, "Assignment"))

while pq:
    priority, task = heapq.heappop(pq)
    print(priority, task)
