class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for val in nums:
            freq[val] = 1 + freq.get(val, 0)
        
        heap = []
        for val in freq.keys():
            heapq.heappush(heap, [freq[val], val])
            if len(heap) > k:
                heapq.heappop(heap)
        
        most_frequent_values = []
        for i in range(k):
            most_frequent_values.append(heapq.heappop(heap)[1])

        return most_frequent_values