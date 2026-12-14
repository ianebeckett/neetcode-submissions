class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        value_index = {}
        for i in range(len(nums)):
            value_index[nums[i]] = i

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in value_index and value_index[complement] != i:
                result = [i, value_index[complement]]
                result.sort()
                return result