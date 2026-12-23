class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        freq = {}
        for i in tasks:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] +=1
        rounds = 0
        for count in freq.values():
            if count == 1:
                return -1
            rounds += (count + 2) // 3
        return rounds