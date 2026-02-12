class SystemModel:

    def __init__(self, a: float, delta: float):
        self.a = a
        self.delta = delta

    # Compute the probability of success for expert type s vs task type c
    def p_success(self, s, c):
        if (s == 1 and c == 1) or (s == 2 and c == 1):
            return 1 - (self.delta)/2
        elif (s == 1 and c == 2):
            return self.a
        elif (s == 2 and c == 2):
            return self.delta
        else:
            raise ValueError(f"Invalid expert {s} or task type {c}")
    
    # We only pass zc1 since zc2 = 1 - zc1
    def psi(s: int, zc1: float):
        pass