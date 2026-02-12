import heapq
from ArrivalEvent import ArrivalEvent

eventQ = []

e1 = ArrivalEvent(44)
e2 = ArrivalEvent(2)

heapq.heappush(eventQ, e1)
heapq.heappush(eventQ, e2)

print(heapq.heappop(eventQ).time)


# TODO : Schedule first arrival at random time drawn from Exp(lambda), Pop, Print, Schedule next arrival time
