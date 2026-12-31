class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        s = {}
        for i in nums:
            if i not in s:
                s[i] = 1
            else:
                s[i] += 1
        for k,v in s.items():
            if v>=2:
                return k