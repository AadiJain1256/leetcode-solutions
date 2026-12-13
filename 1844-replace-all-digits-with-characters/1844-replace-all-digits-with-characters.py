class Solution:
    def replaceDigits(self, s: str) -> str:
        
        new=""
        for i,ch in enumerate(s):
            if ch.isdigit():
                new+=chr(ord(s[i-1])+int(ch))
            else:
                new+=ch

        return new