class Solution(object):

  def minPathSum(self, grid):
    m = len(grid)
    n = len(grid[0])

    # Initialize dp with the first row's cumulative sums
    dp = [0] * n
    dp[0] = grid[0][0]
    for col in range(1, n):
      dp[col] = dp[col - 1] + grid[0][col]

    # Update row by row for the remaining rows
    for row in range(1, m):
      # First column can only come from directly above
      dp[0] += grid[row][0]
      for col in range(1, n):
        # Take the minimum of coming from above (dp[col]) or left (dp[col - 1])
        dp[col] = grid[row][col] + min(dp[col], dp[col - 1])

    return dp[-1]
