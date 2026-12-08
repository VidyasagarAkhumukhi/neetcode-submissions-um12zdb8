class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        #each task is one unit of time
        #minimize the idle time for cpu

        count = Counter(tasks)
        maxheap = [-cnt for cnt in count.values()]
        heapq.heapify(maxheap)

        time = 0
        q = deque() #stores [-cnt, idletime]

        while maxheap or q:
            time += 1

            if maxheap:
                cnt = 1 + heapq.heappop(maxheap)
                if cnt:
                    q.append([cnt, time + n])
            
            if q and q[0][1] == time:
                heapq.heappush(maxheap, q.popleft()[0])
        return time