class MedianFinder:

    def __init__(self):
        self.small , self.large = [] , []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small , -1*num)

        if(self.small and self.large and
             -1* self.small[0] >self.large[0]):
             val = -1 * heappq.heappop(self.small)
             heapq.heapush(self.large, val)
        if len(self.small) > len(self.large) + 1:
            val = -1 * heappq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small):
             val = -1 * heappq.heappop(self.large)
             heapq.heapush(self.small, -1* val)



            
        

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        if len(self.large) > len(self.small):
            return self.large[0]

        return(-1 * self.small[0] + self.large[0]) / 2 

        
        