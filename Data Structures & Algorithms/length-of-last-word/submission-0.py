class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        my_s = s.split()
        return len(my_s[-1])