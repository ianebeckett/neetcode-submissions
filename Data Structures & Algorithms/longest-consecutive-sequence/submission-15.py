class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
       num_set = set(nums) 
       longest = 0
       for i in range(len(nums)):
        if nums[i] - 1 in num_set: continue
        length = 0
        while nums[i] + length in num_set:
            length += 1
        if length > longest:
            longest = length
       return longest