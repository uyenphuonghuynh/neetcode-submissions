class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda pair:pair[1])
        count = 0
        lastEnd = intervals[0][1]
        for interval in intervals[1:]:
            s, e = interval
            if lastEnd > s:
                count += 1
            else:
                lastEnd = e
        return count
            