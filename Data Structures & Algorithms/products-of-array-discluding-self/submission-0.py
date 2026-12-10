class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [0] * n
        prefix_arr = [0] * n
        suffix_arr = [0] * n

        prefix_arr[0] = 1
        suffix_arr[n - 1] = 1
        result = [0] * n
        
        for i in range(1, n):
            prefix_arr[i] = nums[i - 1] * prefix_arr[i - 1]
        for i in range(n-2, -1, -1):
            suffix_arr[i] = nums[i + 1] * suffix_arr[i + 1]
        for i in range(n):
            result[i] = prefix_arr[i] * suffix_arr[i]
        return result
    





        #print(prefix)
           
