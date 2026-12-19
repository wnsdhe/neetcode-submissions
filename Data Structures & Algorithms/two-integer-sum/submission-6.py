class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tempMap = {}
        for index, num in enumerate(nums):
            if num in tempMap:
                return [tempMap[num], index]
            tempMap[target-num] = index
        return None