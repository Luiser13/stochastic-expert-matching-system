import numpy as np
from event import Event
from fes import FES

# Quick sanity check / scratch script to verify FES and Event work correctly
# Runs a simple Poisson arrival process with lambda = 0.85 for T = 10 time units

T = 10

fes = FES()

# Schedule the first arrival
time = np.random.exponential(1 / 0.85)
e = Event(time, Event.ARRIVAL, "task")
fes.add(e)
t = time
while t < T:
    e = fes.next()
    t = e.time
    print("Event at time ", t)
    if e.eventType == Event.ARRIVAL:
        # handle arrival logic
        print("event arrived")
        new_time = np.random.exponential(1 / 0.85)
        next_e = Event(new_time + t, Event.ARRIVAL, "task")
        fes.add(next_e)
    elif e.eventType == Event.COMPLETION:
        # handle completion logic
        print("event completed")
