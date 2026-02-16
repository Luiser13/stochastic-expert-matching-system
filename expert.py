class Expert:

    def __init__(self, expert_id):
        self.expert_id = expert_id
        self.isBusy = False
        self.current_task = None
    
    # Simple helper to check bust state
    def isBusy(self):
        return self.isBusy
    
    # Start the task and therefore set the expert to busy aswell
    def startTask(self, task):
        self.isBusy = True
        self.current_task = task
        pass

    # Complete the task and set the expert to not busy anymore
    # Return the completed task for info
    def completeTask(self, task):
        self.isBusy = False
        completed_task = self.current_task
        self.current_task = None
        return completed_task