class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
      count = defaultdict(int)
      for num in nums:
        count[num] += 1
      top_k = []
      unique = list(set(nums))
      for i in range(len(unique)):
        heapq.heappush(top_k, (count[unique[i]], unique[i]) )
        if len(top_k) > k:
          heapq.heappop(top_k)
      return [num for (_, num) in top_k]