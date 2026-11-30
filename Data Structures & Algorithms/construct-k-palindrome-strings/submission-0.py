class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if len(s) < k:
            return False
            
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        odd_cnt = 0

        for val in freq.values():
            if val % 2 == 1:
                odd_cnt += 1

        return odd_cnt <= k