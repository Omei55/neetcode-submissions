class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m , n = len(board) , len(board[0])
        stk = []

        # first and last row
        for j in range(n):
            if board[0][j] == 'o':
                stk.append((0,j))
            if m>1 and board[m-1][j] == 'o':
                stk.append((m-1,j))

        #first and last column
        for i in range(1,m-1):
            if board[i][0] == 'o':
                stk.append((i,0))
            if n>1 and board[i][n-1] == 'o':
                stk.append(i,n-1)

        while stk:
            i,j = stk.popleft()
            board[i][j] = 's'
            for ioff , joff in [(1,0),(-1,0),(0,1),(0,-1)]:
                r,c = i+ioff, j + joff
                if 0 <= r <= m and 0 <= c <= n  and board[r][c] =='o':
                    stk.append((r,c))

        for i in range(m):
            for j in range(n):
                if board[i][j] == 's':
                    board[i][j] = 'o'
                elif board[i][j] == 'o':
                    board[i][j] = 'x'





        