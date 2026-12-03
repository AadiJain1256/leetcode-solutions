class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seta=set()
        i=0
        j=0
        count=0
        max_count=0
        while j<len(s):
            
            if s[j] not in seta:
                seta.add(s[j])
                count+=1
                max_count=max(max_count,count)
                j+=1
            else:
                i+=1
                j=i
                seta.clear()
                count=0

        return max_count
