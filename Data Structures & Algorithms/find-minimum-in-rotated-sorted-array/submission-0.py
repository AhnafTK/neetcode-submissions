class Solution:
    def findMin(self, nums: List[int]) -> int:
        # one part is always sorted, and the other part contains the rotation (and the minimum element).
        l = 0
        r = len(nums) - 1

        while l < r:
            m = l + (r - l) // 2
            if nums[m] < nums[r]:
                r = m
            else:
                l = m + 1
        return nums[l]



