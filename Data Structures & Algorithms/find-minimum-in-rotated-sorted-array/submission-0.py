class Solution:
    def findMin(self, nums: List[int]) -> int:
        if (len(nums) == 1):
            return nums[0]
        if (nums[0] < nums[len(nums)-1]):
            return nums[0]
        mid = len(nums)//2
        firstHalf = nums[:mid]
        secondHalf = nums[mid:]
        if (nums[0] > nums[mid-1]):
            return self.findMin(firstHalf)
        else:
            return self.findMin(secondHalf)