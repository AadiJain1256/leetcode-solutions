class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        low=0
        high=((len(matrix))*len(matrix[0]))-1
        while low<=high:
            mid=(low+high)//2
            row=mid//len(matrix[0])
            column=mid%len(matrix[0])
            if matrix[row][column]==target:
                return True
            elif matrix[row][column]>target:
                high=mid-1
            else:
                low=mid+1
        return False
                