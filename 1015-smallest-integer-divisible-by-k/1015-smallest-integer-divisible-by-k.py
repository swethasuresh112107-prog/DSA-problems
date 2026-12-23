class Solution(object):
    def smallestRepunitDivByK(self, k):
        num = 0

        for i in range(1, k + 1):
            num = (num * 10 + 1) % k

            if num == 0:
                return i

        return -1