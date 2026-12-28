class Solution:
    def countBits(self, n: int) -> list[int]:
        li = []
        for i in  range(n+1):
            count = 0
            while i>0:
                x = i%2
                i = i//2
                if(x==1):
                    count+=1
            li.append(count)
        return li
                
        