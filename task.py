from system_model import SystemModel

class Task:
    def __init__(self, true_type: int, arrival_time: float):
        self.true_type = true_type
        self.arrival_time = arrival_time
        self.mixed_type = (0.5,0.5) # Initial belief is 50/50 - uniform prior over task types
        self.departure_time = None # Set on successful completion

    # z' = phi(z) - update the belief after a failed service attempt
    def update_belief(self, expert_type, system_model):
        # Update using phi on expert id and zc1
        new_mixed_type = system_model.phi(expert_type, self.mixed_type[0])
        self.mixed_type = new_mixed_type

    # Return time spent in system from arrival to successful departure
    def sojourn_time(self):
        if self.departure_time is None:
            raise ValueError("Task has not departed yet.")
        return self.departure_time - self.arrival_time
