class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        n, m = len(grid), len(grid[0])
        q = deque()
        vis = set()
        fresh = 0
        for i in range(n):
            for j in range(m):

                if grid[i][j] == 2:
                    q.append((i, j, 0))
                    vis.add((i, j))
                if grid[i][j] == 1:
                    fresh += 1

        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        ans = 0
        while q:
            # print("fresh: ", fresh)
            # print("queue: ", q)
            r, c, mn = q.popleft()
            ans = max(ans, mn)

            for dr in dirs:
                nr = r + dr[0]
                nc = c + dr[1]
                if (
                    nr < 0
                    or nr == n
                    or nc < 0
                    or nc == m
                    or grid[nr][nc] == 0
                    or (nr, nc) in vis
                ):
                    continue
                vis.add((nr, nc))
                q.append((nr, nc, mn + 1))
                fresh -= 1

        # print(grid)
        return ans if not fresh else -1
