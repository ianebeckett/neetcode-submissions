class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
       # preprocesses to skip duplicates and create monotonicity for 2pt
       nums.sort() 
       
       triplets = []
       for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i-1]: continue
        # a+b+c = 0 => a = -(b+c)
        # use two pointers to find b and c
        left = i+1
        right = len(nums)-1
        while left < right:
            sum = nums[i] + nums[left] + nums[right]
            if sum == 0:
                triplets.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left-1]:
                    left += 1
                while left < right and nums[right] == nums[right+1]:
                    right -= 1
            elif sum < 0:
                left += 1
            elif sum > 0:
                right -= 1
       return triplets