import unittest
import sys
import heapq
sys.path.append('..')

from event import Event
from task import Task

class MockExpert:
    pass

class TestEvent(unittest.TestCase):

    def setUp(self):
        self.task = Task(true_type=1, arrival_time=0.0)
        self.expert = MockExpert()

    def test_class_constants(self):
        # ARRIVAL and COMPLETION should be 0 and 1 respectively
        self.assertEqual(Event.ARRIVAL, 0)
        self.assertEqual(Event.COMPLETION, 1)

    def test_arrival_initialization(self):
        # server defaults to None for arrivals
        e = Event(time=1.5, eventType=Event.ARRIVAL, task=None)
        self.assertEqual(e.time, 1.5)
        self.assertEqual(e.eventType, Event.ARRIVAL)
        self.assertIsNone(e.task)
        self.assertIsNone(e.server)

    def test_completion_initialization(self):
        # Completion event should store task and server
        e = Event(time=5.0, eventType=Event.COMPLETION, task=self.task, server=self.expert)
        self.assertEqual(e.time, 5.0)
        self.assertEqual(e.eventType, Event.COMPLETION)
        self.assertEqual(e.task, self.task)
        self.assertEqual(e.server, self.expert)

    def test_lt_earlier_is_less(self):
        e1 = Event(1.0, Event.ARRIVAL, None)
        e2 = Event(2.0, Event.ARRIVAL, None)
        self.assertTrue(e1 < e2)
        self.assertFalse(e2 < e1)

    def test_lt_equal_times(self):
        # Equal times should not satisfy lt in either direction
        e1 = Event(1.0, Event.ARRIVAL, None)
        e2 = Event(1.0, Event.COMPLETION, None)
        self.assertFalse(e1 < e2)
        self.assertFalse(e2 < e1)

    def test_repr_arrival(self):
        e = Event(2.5, Event.ARRIVAL, self.task)
        r = repr(e)
        self.assertIn("Arrival", r)
        self.assertIn("2.5", r)

    def test_repr_completion(self):
        e = Event(7.0, Event.COMPLETION, self.task)
        r = repr(e)
        self.assertIn("Completion", r)
        self.assertIn("7.0", r)

    def test_heapq_compatible(self):
        # Should work correctly as min-heap entries
        events = [
            Event(3.0, Event.ARRIVAL, None),
            Event(1.0, Event.COMPLETION, None),
            Event(2.0, Event.ARRIVAL, None)
        ]
        heapq.heapify(events)
        self.assertEqual(heapq.heappop(events).time, 1.0)
        self.assertEqual(heapq.heappop(events).time, 2.0)
        self.assertEqual(heapq.heappop(events).time, 3.0)


if __name__ == '__main__':
    unittest.main()
