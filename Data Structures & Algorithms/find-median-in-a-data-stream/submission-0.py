import heapq

class MedianFinder:

    def __init__(self):
        # small is a max-heap (implemented by negating values)
        # large is a min-heap
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        # Push to max-heap (small) first
        heapq.heappush(self.small, -1 * num)

        # Ensure every element in small is <= every element in large
        if self.small and self.large and (-1 * self.small[0]) > self.large[0]:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # Balance sizes so they differ by at most 1
        if len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-1 * self.small[0])
        if len(self.large) > len(self.small):
            return float(self.large[0])
        
        return (-1 * self.small[0] + self.large[0]) / 2.0
