class Solution:
    def longestPalindrome(self, s: str) -> str:
        resIndx = 0
        reslen = 0
        for i in range(len(s)):
            #odd:
            l = i 
            r = i 
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > reslen:
                    reslen = r - l + 1
                    resIndx = l 
                l -= 1
                r += 1
            #even 
            l = i 
            r = i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:   
                if (r - l + 1) > reslen:
                    reslen = r - l +1 
                    resIndx = l
                l -= 1
                r += 1
        return s[resIndx: resIndx + reslen]
