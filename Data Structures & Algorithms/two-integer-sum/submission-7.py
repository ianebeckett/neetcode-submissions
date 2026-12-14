class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       index = {}
       # rhs identical keys smear lhs with their index.
       for i in range(len(nums)):
        index[nums[i]] = i

       # search from left to right -> lookup rhs complement (haven't seen)
       for i in range(len(nums)):
        complement = target - nums[i]
        if complement in index and index[complement] != i:
            return [i, index[complement]]
       # solution guaranteed to exist in nums