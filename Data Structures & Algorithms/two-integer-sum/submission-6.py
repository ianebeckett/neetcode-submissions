class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        index = {}
        for i in range(len(nums)):
            index[nums[i]] = i

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in index and index[complement] != i:
                return [i, index[complement]]