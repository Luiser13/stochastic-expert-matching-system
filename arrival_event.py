# Lightweight event used solely to schedule the next arrival in the FES
# Kept separate from Event to avoid carrying unnecessary task/server fields
class ArrivalEvent:
    def __init__(self, time) -> None:
        self.time = time

    # Required by heapq to compare events and maintain the priority queue ordering
    def __lt__(self, event):
        return self.time < event.time
