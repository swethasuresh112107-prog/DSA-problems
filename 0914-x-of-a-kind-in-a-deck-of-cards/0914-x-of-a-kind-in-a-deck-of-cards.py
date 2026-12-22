class Solution(object):
    def hasGroupsSizeX(self, deck):
      
        count = {}

        for num in deck:
            count[num] = count.get(num, 0) + 1

        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        result = 0
        for freq in count.values():
            result = gcd(result, freq)

        return result >= 2
        