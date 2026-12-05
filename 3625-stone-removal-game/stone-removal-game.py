class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10 :
            return False
        if n == 10:
            return True
        nex = 10
        counter = 0
        while n >=nex:
            
            n -=nex
            nex-=1
            counter+=1
      
        if counter %2==1:
            return True
        return False
        
        

        