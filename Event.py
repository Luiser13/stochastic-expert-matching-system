class Event:
    ARRIVAL = 0
    COMPLETION = 1

    def __init__(self, time, eventType, task, server=None) -> None:
        self.time = time
        self.eventType = eventType
        self.task = task
        self.server = server

    def __lt__(self, event):
        return self.time < event.time

    def __repr__(self):
        s = ["Arrival", "Completion"]
        return f"{s[self.eventType]} of task {self.task} at t = {self.time}"
