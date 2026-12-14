class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        time O(n)
        space O(1)
        '''
        res = [1] * len(nums)

        def multiply_across(a, i, j):
            step = 1 if i < j else -1
            prod = 1
            for index in range(i, j, step):
                a[index] *= prod
                prod *= nums[index]

        multiply_across(res, 0, len(nums))
        multiply_across(res, len(nums) -1, -1)
        return res