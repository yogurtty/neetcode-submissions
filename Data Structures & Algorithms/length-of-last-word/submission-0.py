class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        count = 0
        inc = True
        for char in s:
            if char == ' ':
                inc = False
            else:
                if (inc):
                    count += 1
                else:
                    count = 1
                    inc = True
        return count
            
        