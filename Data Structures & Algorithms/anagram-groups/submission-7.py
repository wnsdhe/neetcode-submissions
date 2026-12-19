from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)
        for word in strs:
            ans[self.getCountString(word)].append(word)
        return list(ans.values())
    def getCountString(self, word: str) -> str:
        countArr = [0]*27
        tempStr = "#"
        for character in word:
            countArr[ord(character) - ord('a')] += 1
        for num in countArr:
            tempStr += "#"
            tempStr += str(num)
        return tempStr
