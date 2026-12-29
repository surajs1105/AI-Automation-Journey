import heapq

pq = []
heapq.heappush(pq, (2, "Assignment"))
heapq.heappush(pq, (1, "Emergency"))
heapq.heappush(pq, (3, "Reading"))
while pq:
    print(heapq.heappop(pq))
