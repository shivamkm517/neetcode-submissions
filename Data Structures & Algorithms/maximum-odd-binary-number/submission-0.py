class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        cnt_ones = s.count("1")

        zero = len(s) - cnt_ones

        return "1" * (cnt_ones - 1) + "0" * zero + "1"

        