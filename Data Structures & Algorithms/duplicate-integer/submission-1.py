class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tempSet = set()
        for num in nums:
            if num in tempSet:
                return True
            tempSet.add(num)
        return False