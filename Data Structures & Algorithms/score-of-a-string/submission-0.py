class Solution:
    def scoreOfString(self, s: str) -> int:
        my_list = [abs(ord(s[i]) - ord(s[i-1])) for i in range(1,len(s))]
        return sum(my_list)