# Encodes the service model parameters and the belief update functions
# a = prob of expert 1 succeeding on type 2 task, delta = base difficulty parameter
class SystemModel:

    def __init__(self, a: float, delta: float):
        self.a = a
        self.delta = delta

    # Compute the probability of success for expert type s vs task type c
    # Both expert types succeed on type 1 tasks with prob 1 - delta/2
    def p_success(self, s, c):
        if (s == 1 and c == 1) or (s == 2 and c == 1):
            return 1 - (self.delta)/2
        elif (s == 1 and c == 2):
            return self.a
        elif (s == 2 and c == 2):
            return self.delta
        else:
            raise ValueError(f"Invalid expert {s} or task type {c}")
    
    # Psi function, for the probabilities of failure
    # We only pass zc1 since zc2 = 1 - zc1
    def psi(self, s: int, zc1: float):
        zc2 = 1 - zc1
        return (zc1)*(1 - self.p_success(s, 1)) + (zc2)*(1 - self.p_success(s, 2))
    
    # Phi function to return the updated belief distribution after a failure
    # Applies Bayes' rule conditioned on the failed service attempt
    def phi(self, s: int, zc1: float):
        zc2 = 1 - zc1
        psi_val = self.psi(s, zc1)

        # Compute the new distribution for each z

        z_c1_new = zc1*(1 - self.p_success(s, 1)) / psi_val
        z_c2_new = zc2*(1 - self.p_success(s, 2)) / psi_val

        # Check that the new probabities are valid
        assert abs(z_c1_new + z_c2_new - 1.0) < 1e-10, "Probabilities should sum to 1"

        return (z_c1_new, z_c2_new)
    
