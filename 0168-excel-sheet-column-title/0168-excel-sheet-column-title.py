class Solution(object):
    def convertToTitle(self, columnNumber):
        
        result = ""

        while columnNumber > 0:
            columnNumber -= 1

            remainder = columnNumber % 26

            char = chr(remainder + 65)

            result = char + result

            columnNumber //= 26

        return result
        