class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for val in nums:
            freq[val] = 1 + freq.get(val, 0)
            
        freq_val = []
        for value, frequency in freq.items():
            freq_val.append([frequency, value])
        freq_val.sort()
        
        most_frequent_values = []
        while len(most_frequent_values) < k:
            most_frequent_values.append(freq_val.pop()[1])

        return most_frequent_values