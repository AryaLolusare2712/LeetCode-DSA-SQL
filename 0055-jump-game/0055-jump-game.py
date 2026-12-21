class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        result = 0

        for  i in range(len(nums)):
            if i > result:
                return False
            
            result = max(result, i + nums[i])
        
        return True