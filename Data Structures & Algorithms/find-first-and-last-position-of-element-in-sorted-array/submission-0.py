class Solution:
    def findLeftmost(self, nums, target, n):
        start = 0
        end = n - 1
        res = -1

        while start <= end:
            mid = start + (end - start) // 2

            if nums[mid] == target:
                res = mid
                end = mid - 1
            elif target > nums[mid]:
                start = mid + 1
            else:
                end = mid - 1

        return res

    def findRightmost(self, nums, target, n):
        start = 0
        end = n - 1
        res = -1

        while start <= end:
            mid = start + (end - start) // 2

            if nums[mid] == target:
                res = mid
                start = mid + 1
            elif target > nums[mid]:
                start = mid + 1
            else:
                end = mid - 1

        return res

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)

        left_most = self.findLeftmost(nums, target, n)
        right_most = self.findRightmost(nums, target, n)

        return [left_most, right_most]