class Solution:
    def removeStars(self, s: str) -> str:

        answer = []
        for i in range(len(s)):
            if s[i] == "*":
                answer.pop()
            else:
                answer.append(s[i])
        return "".join(answer) 