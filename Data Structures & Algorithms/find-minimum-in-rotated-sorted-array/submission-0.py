class Solution:
    def findMin(self, nums: List[int]) -> int:
       # 3, 1, 2 
       # min heap
       heap = []
       for num in nums:
        heapq.heappush(heap, num)
       return heapq.heappop(heap)