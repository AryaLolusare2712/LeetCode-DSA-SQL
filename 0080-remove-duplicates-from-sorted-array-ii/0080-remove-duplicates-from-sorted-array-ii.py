class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a = min(2, len(nums))

        for i in range(2, len(nums)):
            if nums[i] != nums[a - 2]:
                nums[a] = nums[i]
                a += 1

        return a