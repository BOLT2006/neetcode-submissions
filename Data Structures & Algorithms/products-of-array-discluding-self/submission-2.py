
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = []

        # Prefix product from start
        pf = []

        # Suffix product from end
        pe = []

        pfp = 1
        pep = 1

        for num in nums:
            pfp *= num
            pf.append(pfp)

        for num in nums[::-1]:
            pep *= num
            pe.append(pep)

        pe.reverse()

        for i in range(len(nums)):

            prev = pf[i-1] if i > 0 else 1
            nxt = pe[i+1] if i < len(nums)-1 else 1

            res.append(prev * nxt)

        return res
