class Solution:
    def maxProfit(self, n: list[int]) -> int:
        x=0
        mini=n[0]
        for i in range(len(n)):
            mini=min(mini,n[i])
            x = max(x,n[i]-mini)
        return x
