# General event class used in the FES, covers both arrivals and completions
class Event:
    # Integer constants to identify the event type
    ARRIVAL = 0
    COMPLETION = 1

    def __init__(self, time, eventType, task, server=None) -> None:
        self.time = time
        self.eventType = eventType
        self.task = task
        # server is only set for completion events, None for arrivals
        self.server = server

    # Required by heapq to compare events and maintain the priority queue ordering
    def __lt__(self, event):
        return self.time < event.time

    def __repr__(self):
        s = ["Arrival", "Completion"]
        return f"{s[self.eventType]} of task {self.task} at t = {self.time}"
