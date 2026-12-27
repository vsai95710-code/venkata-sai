class Solution(object):
    def uniquePaths(self, m, n):
        # Start with the first row, where every cell has 1 unique path
        dp = [1] * n

        # Update row by row for the remaining m - 1 rows
        for _ in range(1, m):
            for col in range(1, n):
                # dp[col] (above) + dp[col - 1] (left)
                dp[col] += dp[col - 1]

        return dp[-1]
