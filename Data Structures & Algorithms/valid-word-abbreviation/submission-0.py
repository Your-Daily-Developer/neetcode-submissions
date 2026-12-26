class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i = j = 0                      # i for word, j for abbr
        
        while i < len(word) and j < len(abbr):
            if abbr[j].isdigit():
                # Leading zero is not allowed
                if abbr[j] == '0':
                    return False
                
                num = 0
                while j < len(abbr) and abbr[j].isdigit():
                    num = num * 10 + int(abbr[j])
                    j += 1
                
                i += num               # skip that many characters in word
            else:
                # Must match the letter
                if word[i] != abbr[j]:
                    return False
                i += 1
                j += 1
        
        # Both pointers must finish exactly at the end
        return i == len(word) and j == len(abbr)