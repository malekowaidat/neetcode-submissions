class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = {
            "+": lambda a, b: b + a,
            "*": lambda a, b: b * a,
            "-": lambda a, b: b - a,
            "/": lambda a, b: int(b / a)
        }

        lastVal = []
        for token in tokens:
            if token in operands:
                lastVal.append(operands[token](lastVal.pop(), lastVal.pop()))
            else:
                lastVal.append(int(token))       
        return lastVal[-1]