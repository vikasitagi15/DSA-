class Solution(object):
    def minimumSteps(self, s):
        """
        :type s: str
        :rtype: int
        """
        z=0
        count=0
        i=len(s)-1
        while i>=0:
            if s[i]=="0":
                z+=1
            else:
                count+=z
            i-=1
        return count            

        
