class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        count = defaultdict(int)
        for num in nums:
            count[num] += 1

        nums.sort() # enables skipping repeat numbers
        triplets = []
        # fix two numbers and lookup the number that cancels them out (O(n^2))
        # use a + b + c = 0
        for i in range(len(nums)-1):
            count[nums[i]] -= 1
            if i > 0 and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, len(nums)):
                count[nums[j]] -= 1
                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                complement = -(nums[i] + nums[j])
                if count[complement] > 0:
                    triplets.append([nums[i], nums[j], complement]) 
                    
            # new i; restore js to recount them
            for j in range(i+1, len(nums)):
                count[nums[j]] += 1

        return triplets