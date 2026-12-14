class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       count = defaultdict(int)
       for num in nums:
        count[num] += 1

       # heap methods: heapq.heappush, heapq.heappop 
       # use tuples [count, num] to enable heapsort by count
       heap = []
       for num in count.keys():
        heapq.heappush(heap, [count[num], num])
        if len(heap) > k:
         heapq.heappop(heap)

       # format output by removing counts 
       top_k = []
       for i in range(k):
        top_k.append(heapq.heappop(heap)[1])
       return top_k