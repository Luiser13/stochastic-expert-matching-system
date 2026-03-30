import heapq


# Future Event Set - a min-heap ordered by event time
class FES:
    def __init__(self):
        self.events = []

    # Push a new event onto the heap
    def add(self, event):
        heapq.heappush(self.events, event)

    # Pop and return the next (earliest) event
    def next(self):
        return heapq.heappop(self.events)

    def isEmpty(self):
        return len(self.events) == 0

    def __repr__(self):
        # Note that if you print self.events, it would not appear to be sorted
        # (although they are sorted internally).
        # For this reason we use the function 'sorted'
        s = ""
        sortedEvents = sorted(self.events)
        for e in sortedEvents:
            s += f"{e}\n"
        return s

