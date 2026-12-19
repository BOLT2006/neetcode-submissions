class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res = res + str(len(s))+ "_" + s
        return res

    def decode(self, s: str) -> List[str]:
        index = 0
        data = []

        while index < len(s):
            start = index
            while s[index] != "_":
                index += 1
            length = int(s[start : index])
            current = s[index + 1 : index + 1 + length]
            data.append(current)
            index = length + 1 + index

        return data

