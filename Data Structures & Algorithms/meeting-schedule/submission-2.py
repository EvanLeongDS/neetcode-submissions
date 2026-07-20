"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # base case check 
        if not intervals:
            return True

        intervals.sort(key = lambda x: x.start)
        last_start = intervals[0].start #a
        last_end = intervals[0].end #b
        for interval in intervals[1:]:
            if last_start <= interval.end and interval.start < last_end:
                return False
            else:
                last_start = interval.start
                last_end = interval.end
        return True
        
