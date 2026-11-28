class Solution(object):
    def totalNumbers(self, digits):
        """
        :type digits: List[int]
        :rtype: int
        """
        l=[]
        for i in range(len(digits)):
          if digits[i]!=0:
            for j in range(len(digits)):
                for k in range(len(digits)):
                    if digits[k]%2 == 0 and i!=j and j!=k and i!=k:
                        num = digits[i]*100 + digits[j]*10 + digits[k]
                        l.append(num)

        return len(set(l))