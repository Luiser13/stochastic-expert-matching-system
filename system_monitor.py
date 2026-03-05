import statistics

class SystemMonitor:
    """
    Passively collects sojourn time statistics during a simulation run.
    Filters out tasks that arrived before the warmup period.
    """

    def __init__(self, warmup_period: float):
        self.warmup_period = warmup_period
        self.sojourn_times = []

    def record_task_departure(self, task, current_time: float):
        # Filter tasks wrt the warm up period
        if task.arrival_time >= self.warmup_period:
            
            # Check that the departure has happened, just for edge case coverage
            assert task.departure_time is not None, \
            "SystemMonitor.record_task_departure() called with task that hasn't departed yet."
            
            # Append the sojourn time to the list
            sojourn = task.sojourn_time()
            self.sojourn_times.append(sojourn)
    
    def get_mean_sojourn_time(self):

        # Check that the list of sojourn times is not empty, to avoid dividing by 0
        assert len(self.sojourn_times) > 0, "No sojourn times recorded, cannot compute mean."
        return statistics.mean(self.sojourn_times)
    
    def get_all_sojourn_times(self):
        # Get all the sojourn times helper, just in case
        return self.sojourn_times.copy() # Return a copy since caller can modify (Claude AI suggested this)