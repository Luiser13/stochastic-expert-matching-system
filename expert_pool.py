from expert import Expert

class ExpertPool:
    
    def __init__(self):
        self.experts = []

    # Just append the expert to the experts list
    def addExpert(self, Expert):
        self.experts.append(Expert)
    
    def idleExperts(self):
        # init empty array to return the idles
        idles = []
        # Iterate over all available experts and check their state to return
        for Expert in self.experts:
            if Expert.is_busy == False:
                idles.append(Expert)
        return idles

    def getExpert(self, expert_id):
        # Iterate over the experts and return the one with the matching id
        for Expert in self.experts:
            if Expert.expert_id == expert_id:
                return Expert
        # If no expert is found with the given id, raise an error
        raise ValueError(f"No expert found with id {expert_id}")
    
    # Helper to simply return all experts in the pool
    def getAllExperts(self):
        return self.experts