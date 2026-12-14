class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest_seq_len = 0

        for num in nums:
            if num - 1 in num_set: continue

            seq_len = 1
            while num + seq_len in num_set:
                seq_len += 1 

            longest_seq_len = max(seq_len, longest_seq_len)
            
        return longest_seq_len