class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == '0':
            return 0
        
        n = len(s)
        # dp[i] = ways to decode s[:i]
        prev2 = 1          # dp[0] (empty string)
        prev1 = 1          # dp[1]
        
        for i in range(2, n + 1):
            curr = 0
            
            # Single digit
            if s[i - 1] != '0':
                curr += prev1
            
            # Two digits
            two = int(s[i - 2:i])
            if 10 <= two <= 26:
                curr += prev2
            
            prev2, prev1 = prev1, curr
        
        return prev1