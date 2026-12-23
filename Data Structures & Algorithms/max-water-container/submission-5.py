class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_amount = -1

        while l < r:
            width = abs(l - r)
            height = min(heights[l], heights[r])

            cur_amount = width * height
            max_amount = max(cur_amount, max_amount)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return max_amount
