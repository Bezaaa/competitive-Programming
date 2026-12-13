class Solution:
    def replaceDigits(self, s: str) -> str:
        """  
        english letters even
        digits odd 
        shift (a,5 ) iy will reaturn the necaay
        
        """
        def shift(char , num):
            return  chr(ord(char) + int(num))
        new_s = ""
        for i in range(len(s)):
            if i%2 == 1:
                shifted = shift(s[i-1] , s[i])
                new_s+=shifted
            else:
                new_s+=s[i]
            
        return new_s