class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""
        if len(t) > len(s) :
            return ""
        have, need = {}, {}
        for char in t:
            need[char] = need.get(char, 0) + 1
        
        needNum, haveNum = len(need), 0

        res, resLen = [-1,-1], float("infinity")

        l = 0
        for r in range(len(s)):
            have[s[r]] = have.get(s[r], 0) + 1
            if s[r] in t and have[s[r]] == need[s[r]]:
                haveNum += 1
            while haveNum == needNum:
                have[s[l]] -= 1
                if (s[l] in t and have[s[l]] < need[s[l]]):
                    haveNum -= 1
                    if (r-l) < resLen:
                        res = [l,r]
                        resLen = r-l
                l+=1
        
        return s[res[0]: res[1]+1]