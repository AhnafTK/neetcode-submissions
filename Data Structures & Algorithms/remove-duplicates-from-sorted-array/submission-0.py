class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        uniqueSet = sorted(set(nums))
        nums[:len(uniqueSet)] = uniqueSet
        return len(uniqueSet)

        