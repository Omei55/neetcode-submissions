class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:


        pQue = deque()
        pSeen = set()

        aQue = deque()
        aSeen = set()

        m , n = len(heights) , len(heights[0])

        for j in range(n):
            pQue.append((0,j))
            pSeen.add((0,j))

        for i in range(1,m):
            pQue.append((i,0))
            pSeen.add((i,0))

        for i in range(m):
            aQue.append((i,n-1))
            aSeen.add((i,n-1))
        
        for j in range(0,n-1):
            aQue.append((m-1,j))
        

        def getCoords(que,seen):
            coords = set()
            while que:
                i , j = que.popleft()
                coords.add((i,j))
                for iOff , jOff in [(0,1),(1,0),(-1,0),(0,-1)]:
                    r ,c = i+ iOff, j+ jOff
                    if 0 <= r < m and 0 <= c < n and heights[r][c] >= heights[i][j] and (r,c) not in seen:
                        seen.add((r,c))
                        que.append((r,c))
            return coords
        

        pCoords = getCoords(pQue, pSeen)
        aCoords = getCoords(aQue, aSeen)

        return list(pCoords.intersecetion(aCoords))

    


    
        