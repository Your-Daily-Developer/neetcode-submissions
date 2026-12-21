class Solution:
    def guessNumber(self, n: int) -> int:
        low = 1
        high = n
        
        while low <= high:
            mid = (low + high) // 2
            res = guess(mid)   # ← use this instead of comparing with pick
            
            if res == 0:
                return mid          # found the number
            elif res == -1:
                high = mid - 1      # mid is too high
            else:
                low = mid + 1       # mid is too low
        
        return -1  # should never reach here