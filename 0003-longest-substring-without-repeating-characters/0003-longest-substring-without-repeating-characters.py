class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #brute orce
        # seta=set()
        # i=0
        # j=0
        # count=0
        # max_count=0
        # while j<len(s):
            
        #     if s[j] not in seta:
        #         seta.add(s[j])
        #         count+=1
        #         max_count=max(max_count,count)
        #         j+=1
        #     else:
        #         i+=1
        #         j=i
        #         seta.clear()
        #         count=0

        # return max_count

        dicta={}
        count=0
        max_count=0
        i=0
        j=0
        while j<len(s):
            if s[j]  in dicta and dicta[s[j]]>=i:
                i=dicta[s[j]]+1
            dicta[s[j]]=j
            count=j-i+1
            max_count=max(max_count,count)
            j+=1
        
        return max_count
