class ArrivalEvent:
    def __init__(self, time) -> None:
        self.time = time

    def __lt__(self, event):
        return self.time < event.time
