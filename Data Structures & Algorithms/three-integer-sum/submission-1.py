class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res_set = set()

        for i in range(n - 2):
            my_set = set()

            for j in range(i + 1, n):
                target = -nums[i] - nums[j]

                if target in my_set:
                    temp = [nums[i], nums[j], target]
                    temp.sort()
                    res_set.add(tuple(temp))

                else:
                    my_set.add(nums[j])

        return [list(x) for x in res_set]