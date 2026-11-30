class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range (0,9):
            temp=defaultdict(int)
            for j in range(0,9):
                temp[board[i][j]]=1+temp.get(board[i][j],0)
                if temp[board[i][j]]>1 and board[i][j]!=".":
                    print(i,j,temp)
                    return False
        
        for j in range (0,9):
            temp=defaultdict(int)
            for i in range(0,9):
                temp[board[i][j]]=1+temp.get(board[i][j],0)
                if temp[board[i][j]]>1 and board[i][j]!=".":
                    return False
        
        for k in range (0,9,3):
            for l in range (0,9,3):
                temp=defaultdict(int)
                for i in range (k,k+3):
                    for j in range(l,l+3):
                        temp[board[i][j]]=1+temp.get(board[i][j],0)
                        if temp[board[i][j]]>1 and board[i][j]!=".":
                            return False

        return True
                        
                