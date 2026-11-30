class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        
        if len(s1) != len(s2):
            return False

        if set(s1) != set(s2):
            return False

        mismatch = []

        for i in range(len(s1)):
            if s1[i] != s2[i]:
                mismatch.append(i)

        if len(mismatch) == 0:
            return True

        if len(mismatch) != 2:
            return False

        i, j = mismatch

        return s1[i] == s2[j] and s2[i] == s1[j]