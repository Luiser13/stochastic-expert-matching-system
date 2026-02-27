class Expert:

    # Having separate exoert type and id is a bit redundant for only 2 experts
    # I keep it like that in case we want to change the number of experts in the extra experiment

    def __init__(self, expert_id: int , expert_type: int):
        self.expert_id = expert_id
        self.type = expert_type
        # Check that the expert type is either 1 or 2
        if expert_type not in [1, 2]:
            raise ValueError("expert_type must be 1 or 2")
        self.is_busy = False
        self.current_task = None
    
    # Simple helper to check bust state
    def isBusy(self):
        return self.is_busy
    
    # Start the task and therefore set the expert to busy aswell
    def startTask(self, task):
        self.is_busy = True
        self.current_task = task

    # Complete the task and set the expert to not busy anymore
    # Return the completed task for info
    def completeTask(self):
        self.is_busy = False
        completed_task = self.current_task
        self.current_task = None
        return completed_task