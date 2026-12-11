class Solution:
    def reverseDegree(self, s: str) -> int:
        index=1
        sum=0
        for i in s:
            x=ord('z')-ord(i)+1
            sum=sum+(index*x)
            index+=1
        return sum   