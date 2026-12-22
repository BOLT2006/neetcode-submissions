class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        max_height_left = []
        max_height_right = []
        max_left = 0
        max_right = 0
        res = 0

        for i in range(n):
            max_height_left.append(max_left)
            max_left = max(max_left , height[i])
        
        for i in range(n-1 , -1 , -1):
            max_height_right.append(max_right)
            max_right = max(max_right , height[i])
        
        max_height_right.reverse()

        for i in range(n):
            ans = min(max_height_right[i] , max_height_left[i]) - height[i]
            res += max(0 , ans)
        
        return res
