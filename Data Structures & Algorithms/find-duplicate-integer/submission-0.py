class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        d = {}

        for num in nums:
            if num in d:
                d[num] += 1
            else:
                d[num] = 1

        for key , val in d.items():
            if val > 1:
                return key
        