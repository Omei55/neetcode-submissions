from typing import List
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for n in nums:
            frequency[n] = frequency.get(n,0) + 1

        heap = []
        for n , count in frequency.items():
            heapq.heappush(heap,(n, count))
            if len(heap) > k:
                heapq.heappop(heap)


        result = []
        for n, count in heap:
            result.append(n)
        return result

            
        