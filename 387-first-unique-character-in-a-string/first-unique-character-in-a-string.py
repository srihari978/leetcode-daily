class Solution:
    def firstUniqChar(self, s: str) -> int:
        res = len(s)
        for i in "abcdefghijklmnopqrstuvwxyz":
            first = s.find(i)
            if first != -1 and s.rfind(i) == first:
                if first < res:
                    res = first
        return res if res != len(s) else -1