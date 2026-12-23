class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        l , r = 0 , len(nums) - 1
        k = 0

        while l <= r:
            if nums[l] == val:
                nums[l],nums[r] = nums[r],nums[l]
                r -= 1
            elif nums[r] == val:
                r -= 1
            else:
                l += 1
        
        for num in nums:
            if num != val:
                k += 1
        
        return k

        