class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]],
        src: int, dst: int, k: int
    ) -> int:

        adj = [[] for _ in range(n)]

        for u, v, cost in flights:
            adj[u].append((v, cost))

        q = deque([(0, src, 0)])  # cost, node, flights

        prices = [[float("inf")] * (k + 2) for _ in range(n)]
        prices[src][0] = 0

        while q:
            cost, node, stops = q.popleft()

            if stops == k + 1:
                continue

            for nei, w in adj[node]:
                nextCost = cost + w
                nextStops = stops + 1

                if nextCost < prices[nei][nextStops]:
                    prices[nei][nextStops] = nextCost
                    q.append((nextCost, nei, nextStops))

        ans = min(prices[dst])

        return ans if ans != float("inf") else -1