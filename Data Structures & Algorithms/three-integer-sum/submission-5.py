class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        count = defaultdict(int)
        for num in nums:
            count[num] += 1

        nums.sort()

        triplets = []
        for i in range(len(nums) - 1):
            count[nums[i]] -= 1
            if i > 0 and nums[i] == nums[i-1]: continue
            for j in range(i + 1, len(nums)):
                count[nums[j]] -= 1
                if j - 1 > i and nums[j] == nums[j - 1]: continue
                rhs = -(nums[i]+ nums[j])
                if count[rhs] > 0:
                    triplets.append([nums[i], nums[j], rhs])        
            for j in range(i + 1, len(nums)):
                count[nums[j]] += 1
        return triplets