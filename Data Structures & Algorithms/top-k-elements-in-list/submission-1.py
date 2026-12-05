class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencyCount = {}
        for num in nums:
            frequencyCount[num] = frequencyCount.get(num, 0) + 1
        
        frequencyArray = []
        for number, fCount in frequencyCount.items():
            frequencyArray.append([fCount, number])
        frequencyArray.sort()

        frequentValues = []
        while len(frequentValues) < k:
            frequentValues.append(frequencyArray.pop()[1])
        
        return frequentValues

