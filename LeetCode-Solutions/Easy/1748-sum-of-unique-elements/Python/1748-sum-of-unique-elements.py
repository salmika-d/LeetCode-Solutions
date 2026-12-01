class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        sum = 0
        from collections import Counter 
        count = Counter(nums)
        for i,j in count.items():
            if j == 1:
                sum+=i
        return sum
