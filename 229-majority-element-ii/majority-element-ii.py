class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        d = {}
        x = []
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]]= 1
            else:
                d[nums[i]]+=1
        for k,v in d.items():
            if v > len(nums) // 3:
                x.append(k)
        return x

