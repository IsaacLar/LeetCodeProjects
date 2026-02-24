import math

class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        numberlist = []
        stringNumber = str(x)

        for x in range(0, len(stringNumber)):
            numberlist.append(stringNumber[x])

        y = len(stringNumber) - 1

        for x in range(0, math.ceil(len(stringNumber)/2)):
            if stringNumber[x] != stringNumber[y]:
                return False
            x += 1
            y -= 1

        return True

sol = Solution()

print(sol.isPalindrome(-12221))