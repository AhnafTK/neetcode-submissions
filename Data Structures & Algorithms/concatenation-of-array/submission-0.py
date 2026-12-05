class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        numsLength = len(nums)
        doubleLength = numsLength * 2
        ans = []
        for x in range(doubleLength):
            ans.append(nums[x % numsLength])
        return ans