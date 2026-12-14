class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       count = Counter(nums) 
       top_k = []
       for num, freq in count.items():
        heapq.heappush(top_k, (freq, num))
        if len(top_k) > k:
            heapq.heappop(top_k)
       return [num for freq, num in top_k]