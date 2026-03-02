import statistics

class SystemMonitor:
    """
    Passively collects sojourn time statistics during a simulation run.
    Filters out tasks that arrived before the warmup period.
    """

    def __init__(self, warmup_period: float):
        self.warmup_period = warmup_period
        self.sojourn_times = []

    def record_task_departures(self, task, current_time: float):
        # Filter tasks wrt the warm up period
        if task.arrival_time >= self.warmup_period:
            
            # Check that the departure has happened, just for edge case coverage
            assert task.departure_time is not None, \
            "SystemMonitor.record_task_departure() called with task that hasn't departed yet."
            
            # Append the sojourn time to the list
            sojourn = task.sojourn_time()
            self.sojourn_times.append(sojourn)
        
