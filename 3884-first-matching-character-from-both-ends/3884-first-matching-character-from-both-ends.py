class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i,j=0,len(s)-1
        n=len(s)
        while j>=i:
            if s[i]==s[j]:
                if j==n-i-1:
                    return i
            else:
                j-=1
            i+=1
        return -1