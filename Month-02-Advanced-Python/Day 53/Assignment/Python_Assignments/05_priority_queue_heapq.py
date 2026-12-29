import heapq

tasks = []
heapq.heappush(tasks, (3, "Reading"))
heapq.heappush(tasks, (1, "Emergency"))
heapq.heappush(tasks, (2, "Assignment"))
while tasks:
    priority, task = heapq.heappop(tasks)
    print(f"Priority {priority}: {task}")
