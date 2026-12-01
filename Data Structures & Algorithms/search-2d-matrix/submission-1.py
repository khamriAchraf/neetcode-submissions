class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Find the potential row first
        # The potential row is the row that starts with the biggest value that's not equal to target
        left, right=0, len(matrix)-1
        while left<=right:
            center=(left+right)//2
            if matrix[center][0]>target:
                right=center-1
            elif matrix[center][0]<target:
                left=center+1
            else:
                # The target is actually the first element of its row so that good
                return True
        potential_row=matrix[right]

        # We now search that potential row
        if potential_row[-1]<target:
            return False
        left, right = 0, len(potential_row)-1
        while left<=right:
            center=(left+right)//2
            if potential_row[center]>target:
                right=center-1
            elif potential_row[center]<target:
                left=center+1
            else:
                return True
        return False
        
                