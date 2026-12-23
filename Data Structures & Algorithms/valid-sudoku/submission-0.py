class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col = [{i: 0 for i in range(1, 10)} for _ in range(9)]
        box = [{i: 0 for i in range(1, 10)} for _ in range(9)]
        for idr in range(9):
            row = {i: 0 for i in range(1, 10)}
            for idc in range(9):
                if board[idr][idc] == ".":
                    continue
                rindex = int(idr)
                cindex = int(idc)
                val = int(board[rindex][cindex])
                b = (rindex // 3) * 3 + cindex // 3
                row[val] += 1
                col[cindex][val] += 1
                box[b][val] += 1
                if row[val] > 1 or col[cindex][val] > 1 or box[b][val] > 1:
                    return False
        return True