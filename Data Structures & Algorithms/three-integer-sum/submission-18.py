class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
       nums.sort() 
       triplets = []
       k = 0
       while k < len(nums) - 1 and nums[k] <= 0:
        i = k + 1 
        j = len(nums) - 1
        while i < j:
            if nums[i] + nums[j] == -nums[k]:
                triplets.append( [ nums[k], nums[i], nums[j] ] )
                i += 1
                while i < j and nums[i-1] == nums[i]:
                    i += 1
                j -= 1
                while i < j and nums[j+1] == nums[j]:
                    j -= 1
            elif nums[i] + nums[j] < -nums[k]:
                i += 1
            elif nums[i] + nums[j] > -nums[k]:
                j -= 1
        k += 1
        while k < len(nums) and nums[k-1] == nums[k]:
            k += 1
       return triplets