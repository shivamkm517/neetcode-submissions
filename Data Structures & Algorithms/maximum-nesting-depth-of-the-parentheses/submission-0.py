class Solution:
    def maxDepth(self, s: str) -> int:
        curr = 0
        maxdep = 0

        for ch in s:
            if ch == "(":
                curr += 1
                maxdep = max(maxdep, curr)
            elif ch == ")":
                if curr > 0:
                    curr -= 1

        return maxdep        