class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = {
            "+": lambda a, b: a + b,
            "*": lambda a, b: a * b,
            "-": lambda a, b: a - b,
            "/": lambda a, b: int(a / b)
        }

        lastVal = []
        for token in tokens:
            if token in operands:
                firstVal = lastVal.pop()
                secondVal = lastVal.pop()
                lastVal.append(operands[token](secondVal, firstVal))
            else:
                lastVal.append(int(token))       
        return lastVal[-1]