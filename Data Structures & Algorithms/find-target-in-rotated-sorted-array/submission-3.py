class Solution:
    def search(self, nums: List[int], target: int) -> int:
       l = 0 
       r = len(nums) - 1

       while l < r: 
        m = l + (r - l) // 2


        if nums[l] <= nums[m]:
            target_left_of_mid = nums[l] <= target <= nums[m]
        else:
            target_left_of_mid = not ( nums[m] < target <= nums[r] )

        if target_left_of_mid:
            r = m
        else:
            l = m + 1
       return l if nums[l] == target else -1
