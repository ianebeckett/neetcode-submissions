class Solution:
  def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    nums.sort()
    
    heap = []
    count_num = [0, None]
    i = 0
    while i < len(nums):

      if count_num[1] == None:
        count_num = [1, nums[i]]
        i += 1

      while i < len(nums) and nums[i] == nums[i-1]:
        count_num[0] += 1
        i += 1
      heapq.heappush(heap, count_num)
      count_num = [0, None]

      if len(heap) > k:
        heapq.heappop(heap)

    return [value for count, value in heap]

#      i = 0
#      while i < len(nums):
#        if not count_num[1]:
#          count_num = [0, nums[i]]
#
#        while i < len(nums) - 1 and nums[i] == nums[i + 1]:
#          count_num[0] += 1
#          i += 1
#        heapq.heappush(heap, count_num)
#        i += 1
#
#        if len(heap) > k:
#          heapq.heappop(heap)
#      return heap