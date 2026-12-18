class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        heap = []
        res = []
        for num in nums:
            if num in d:
                d[num] += 1
            else:
                d[num] = 1

# dictionary to heap
        for key , value in d.items():
            heapq.heappush(heap , (-value , key))
# pop the element from the heap
        for i in range(k):
             res.append(heapq.heappop(heap)[1])
        
        return res
