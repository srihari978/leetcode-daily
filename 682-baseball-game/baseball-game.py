class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        for i in operations:
            if i == "C":
                stack.pop()
            elif i == "D":
                stack.append(stack[-1] * 2)
            elif i == "+":
                x = stack[-1]
                stack.append(x + stack[-2])
            else:
                stack.append(int(i))
        record = 0
        while len(stack) != 0:
            record = record + stack[-1]
            stack.pop()
        return record
