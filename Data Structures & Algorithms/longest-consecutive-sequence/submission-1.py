class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        current, streak, i, result = nums[0], 0, 0, 0

        while i < len(nums):
            if current != nums[i]:
                current = nums[i]
                streak = 0
            while i < len(nums) and nums[i] == current:
                i += 1
            streak += 1
            current += 1
            result = max(result, streak)
        return result