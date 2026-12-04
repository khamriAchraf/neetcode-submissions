class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check if two instances of a number A and B are in the same row
        def areInSameRow(xa,ya, xb, yb):
            return xa==xb
        
        def areInSameColumn(xa,ya,xb,yb):
            return ya==yb

        def areInSameSubgrid(xa, ya, xb, yb):
            return xa//3==xb//3 and ya//3==yb//3

        seen={}
        for i in range(9):
            for j in range(9):
                if board[i][j]!='.':
                    value=board[i][j]
                    if value not in seen:
                        seen[value]=[(i,j)]
                    else:
                        for old_coords in seen[value]:
                            if areInSameRow(old_coords[0],old_coords[1], i,j) or areInSameColumn(old_coords[0],old_coords[1], i,j) or areInSameSubgrid(old_coords[0],old_coords[1], i,j):
                                return False
                        seen[value].append((i,j))
        return True