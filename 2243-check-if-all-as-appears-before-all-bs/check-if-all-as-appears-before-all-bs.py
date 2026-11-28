class Solution:
    def checkString(self, s: str) -> bool:
        isBseen = False
        for i in range(len(s)):
            if s[i] == 'b':
                isBseen = True
            if s[i] == 'a' and isBseen == True:
                return False
        return True
                
        