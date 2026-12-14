class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # need the distance between integers
        # can use 2 pointers
        # minimum of the 2 bars decides the height, the distance decides width
        # sometimes 2 of the tallest might not produce the most area, depen on width

        l, r = 0, len(heights) - 1
        max_area = 0

        while l < r:
            curr_height = min(heights[l], heights[r])
            curr_width = r - l
            area = curr_height * curr_width
            max_area = max(area, max_area)

            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                l += 1

        return max_area





