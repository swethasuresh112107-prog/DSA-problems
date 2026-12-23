class Solution(object):
    def titleToNumber(self, columnTitle):
        
        num = 0

        for i in columnTitle:
            value = ord(i) - 64

            num = num * 26 + value

        return num