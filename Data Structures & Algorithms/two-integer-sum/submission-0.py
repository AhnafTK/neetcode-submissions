class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        results = {}
        for i,n in enumerate(nums):
            result = target - nums[i]
            if result in results:
                return [results[result], i]
            results[n] = i

