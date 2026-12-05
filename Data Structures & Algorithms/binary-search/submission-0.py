class Solution:
    def search(self, nums: List[int], target: int) -> int:
        leftPointer = 0
        rightPointer = len(nums) - 1

        while leftPointer <= rightPointer:
            midPointer = (leftPointer + rightPointer) // 2
            if nums[midPointer] < target:
                leftPointer = midPointer + 1
            elif nums[midPointer] > target:
                rightPointer = midPointer - 1
            else:
                return midPointer
        return -1
