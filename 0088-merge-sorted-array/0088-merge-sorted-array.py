class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        result = []
        
        if m > 0:
            for i in range(m):
                result.append(nums1[i])
        
        if n > 0:
            for i in range(n):
                result.append(nums2[i])

        result.sort()

        for i in range(len(result)):
            nums1[i] = result[i]