class Solution(object):
    def firstMissingPositive(self, nums):
        n = len(nums)
        
        # 1. Place each positive integer x (1 <= x <= n) at its target index x - 1
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                target_idx = nums[i] - 1
                nums[i], nums[target_idx] = nums[target_idx], nums[i]
                
        # 2. Find the first index where the expected number i + 1 is missing
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
                
        # 3. All integers 1..n are present, so the answer is n + 1
        return n + 1
