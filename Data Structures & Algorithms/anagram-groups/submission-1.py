class Solution:
    def groupAnagrams(self, s: List[str]) -> List[List[str]]:
        hash_list = {}
        for i in range(len(s)):
            ans = ''.join(sorted(s[i]))
            if ans in hash_list:
                hash_list[ans].append(s[i])
            else:
                hash_list[ans] = [s[i]]
        return list(hash_list.values())
        