class Solution:
    def findNonMinOrMax(self, nums):
        mn = min(nums)
        mx = max(nums)
        for x in nums:
            if x != mn and x != mx:
                return x
        return -1