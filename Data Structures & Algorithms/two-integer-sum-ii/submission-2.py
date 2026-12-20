class Solution:
    def twoSum(self, num: List[int], target: int) -> List[int]:
        l , r = 0 , len(num) - 1

        while l < r :
            total = num[l] + num[r]

            if total == target :
                return [l + 1 , r + 1]
            elif total > target :
                r -= 1
            elif total < target :
                l += 1
