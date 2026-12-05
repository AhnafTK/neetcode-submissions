class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        pK = 0
        for pI in range(len(nums)):
            if nums[pI] != val:
                nums[pK] = nums[pI]
                pK += 1
        return pK

        