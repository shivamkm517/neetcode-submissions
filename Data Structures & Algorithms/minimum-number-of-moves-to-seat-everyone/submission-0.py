class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        seats.sort()
        students.sort()
        minseat = 0
        i = j = 0
        while i < len(seats):
            minseat += abs(seats[i] - students[j])
            i += 1
            j += 1

        return minseat