class Solution(object):

  def uniquePathsWithObstacles(self, obstacleGrid):
    # If the starting square has an obstacle, no paths are possible
    if not obstacleGrid or obstacleGrid[0][0] == 1:
      return 0

    m = len(obstacleGrid)
    n = len(obstacleGrid[0])
    dp = [0] * n
    dp[0] = 1  # 1 way to stand at the start

    for row in range(m):
      for col in range(n):
        if obstacleGrid[row][col] == 1:
          dp[col] = 0  # Obstacle blocks all paths through this cell
        elif col > 0:
          # Add paths from the left (dp[col - 1]) to paths from above (dp[col])
          dp[col] += dp[col - 1]

    return dp[-1]
