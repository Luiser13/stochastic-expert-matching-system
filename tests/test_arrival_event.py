import unittest
import sys
import heapq
sys.path.append('..')

from arrival_event import ArrivalEvent

class TestArrivalEvent(unittest.TestCase):

    def test_initialization(self):
        # Time should be stored correctly
        e = ArrivalEvent(3.5)
        self.assertEqual(e.time, 3.5)

    def test_initialization_zero(self):
        e = ArrivalEvent(0.0)
        self.assertEqual(e.time, 0.0)

    def test_lt_earlier_is_less(self):
        # Earlier event should compare as less than a later one
        e1 = ArrivalEvent(1.0)
        e2 = ArrivalEvent(2.0)
        self.assertTrue(e1 < e2)
        self.assertFalse(e2 < e1)

    def test_lt_equal_times(self):
        # Equal times should not satisfy lt in either direction
        e1 = ArrivalEvent(1.0)
        e2 = ArrivalEvent(1.0)
        self.assertFalse(e1 < e2)
        self.assertFalse(e2 < e1)

    def test_heapq_compatible(self):
        # Should work with heapq - smallest time should come out first
        events = [ArrivalEvent(3.0), ArrivalEvent(1.0), ArrivalEvent(2.0)]
        heapq.heapify(events)
        self.assertEqual(heapq.heappop(events).time, 1.0)
        self.assertEqual(heapq.heappop(events).time, 2.0)
        self.assertEqual(heapq.heappop(events).time, 3.0)


if __name__ == '__main__':
    unittest.main()
