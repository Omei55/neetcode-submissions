class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        maxHeap = []
        count = {}

        for num in nums:
            if num not in count:
                count[num] = 1
            else:
                count[num] += 1
        

        for key in count:
            heapq.heappush(maxHeap , (-count[key], key))

        result = []
        for i in range(k):
            num , value = heapq.heappop(maxHeap)
            result.append(value)

        return result