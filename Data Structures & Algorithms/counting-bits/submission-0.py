class Solution:
    def countBits(self, n: int) -> List[int]:
        arr = [0] * (n + 1)

        for i in range (0, n + 1):
            j = i
            while (j):
                if j & 1:
                    arr[i] += 1
                j >>= 1
        return arr
        