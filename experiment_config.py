class ExperimentConfig:
    """
    Container for all parameters. (Basically a parameter dump)
    Single source of truth for parameter values.
    """
    
    def __init__(self, lambda_val: float, delta: float, policy_type: str, warmup_period: float, 
                 sim_length: float, epsilon: float = 1/40, a: float = 0.5):

        self.lambda_val = lambda_val
        self.delta = delta
        self.policy_type = policy_type
        self.warmup_period = warmup_period
        self.sim_length = sim_length
        self.epsilon = epsilon
        self.a = a
    
    def __repr__(self):
        # This defines how the object is printed
        return (f"ExperimentConfig(λ={self.lambda_val}, δ={self.delta}, "
                f"policy={self.policy_type}, warmup={self.warmup_period}, "
                f"length={self.sim_length})")
    
    