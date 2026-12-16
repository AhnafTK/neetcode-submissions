class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][-1]:
                tempI, tempVal = stack.pop()
                print(tempI)
                print(tempVal)
                result[tempI] = i - tempI
            stack.append((i, temp))
        return result



