class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i = 0
        j = 1

        while j < len(nums):
            if nums[i] != 0:
                i += 1
                if i == j:
                    j += 1

            elif nums[j] == 0:
                j += 1

            else:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j += 1