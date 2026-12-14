class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) == 0:
            return []
        product = 1
        zeroes = 0
        for val in nums:
            if val:
                product *= val
            else:
               zeroes += 1 
        if zeroes > 1:
            return [0] * len(nums)

        out = []
        for val in nums:
            if zeroes:
                out.append(0 if val else product)
            else:
                out.append(product // val)
        return out    