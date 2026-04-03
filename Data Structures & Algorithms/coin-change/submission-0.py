class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        dp = [float('inf')]*(amount+1) # each state of dp gives the min coins required to get the amount i
        dp[0] = 0 # base case when the difference is 0

        for i in range(1, amount+1):
            for c in coins:
                diff = i - c # difference between the target amount and current coin value
                if diff >= 0: # only consider when target amount > coin value
                    dp[i] = min(dp[i], 1+dp[diff])
                else:
                    break
        return dp[amount] if dp[amount] != float('inf') else -1