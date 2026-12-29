class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for col in range(len(matrix[0])):
            low, high = 0, len(matrix) - 1
            while low <= high:
                mid = (low + high) // 2
                if matrix[mid][col] == target:
                    return True
                elif matrix[mid][col] > target:
                    high = mid - 1
                else:
                    low = mid + 1

        return False