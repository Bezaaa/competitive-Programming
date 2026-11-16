class Solution:
    def digitSum(self, s: str, k: int) -> str:
        """  
        1st rule make sure s is greater than k while len(s) > k :
        divide and merge
        will have two pointers and a new striing 


        
        """
        while len(s) > k:
            new_s = ""
            for i in range(0, len(s), k):
                new_s+=str(sum([int(i) for i in s[i:i+k]]))
            s = new_s
        return s




        