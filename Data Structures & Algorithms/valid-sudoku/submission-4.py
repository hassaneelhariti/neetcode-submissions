class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            r=set()
            c=set()
            b=set()
            for j in range(9):
                if board[i][j] !="." and board[i][j] in r:
                    return False
                r.add(board[i][j])
                if board[j][i] !="." and board[j][i] in c:
                    return False
                c.add(board[j][i])

                indxr= 3*(i//3)+ j//3
                indxl= 3*(i%3)+ j%3

                if board[indxr][indxl] !="." and board[indxr][indxl] in b:
                    return False
                b.add(board[indxr][indxl])


        return True