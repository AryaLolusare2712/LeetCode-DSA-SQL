class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        result = 0
        currend = 0
        best = 0

        for i in range(len(nums) - 1):
            result = max(result, i + nums[i])
            
            if currend == i:
                best += 1
                currend = result
        
        return best