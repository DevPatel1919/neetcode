class Solution:
    def trap(self, height: List[int]) -> int:
        maxL, maxR = 0, 0
        l = 0
        r = len(height) - 1
        water = 0

        while l < r:
            if height[l] < height[r]:
                maxL = max(maxL, height[l])
                water += maxL - height[l]
                l += 1
            else:
                maxR = max(maxR, height[r])
                water += maxR - height[r]
                r -= 1
        return water