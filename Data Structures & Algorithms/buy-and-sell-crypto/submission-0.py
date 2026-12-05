class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currentMax = 0
        leftPointer = 0
        rightPointer = 1
        while rightPointer < len(prices):
            if prices[leftPointer] < prices[rightPointer]:
                currentMax = max(prices[rightPointer] - prices[leftPointer], currentMax)
            else:
                leftPointer = rightPointer
            rightPointer += 1
        return currentMax