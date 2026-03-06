import unittest
import sys
sys.path.append('..')

from fes import FES
from event import Event

class TestFES(unittest.TestCase):

    def setUp(self):
        self.fes = FES()

    def test_initialization_empty(self):
        # FES should start empty
        self.assertTrue(self.fes.isEmpty())
        self.assertEqual(len(self.fes.events), 0)

    def test_add_single_event(self):
        e = Event(1.0, Event.ARRIVAL, None)
        self.fes.add(e)
        self.assertFalse(self.fes.isEmpty())

    def test_next_returns_earliest(self):
        # Events added out of order should come out in ascending time order
        self.fes.add(Event(3.0, Event.ARRIVAL, None))
        self.fes.add(Event(1.0, Event.ARRIVAL, None))
        self.fes.add(Event(2.0, Event.ARRIVAL, None))
        self.assertEqual(self.fes.next().time, 1.0)
        self.assertEqual(self.fes.next().time, 2.0)
        self.assertEqual(self.fes.next().time, 3.0)

    def test_isEmpty_after_drain(self):
        self.fes.add(Event(1.0, Event.ARRIVAL, None))
        self.fes.next()
        self.assertTrue(self.fes.isEmpty())

    def test_add_many_events_ordered(self):
        # All events should come out sorted regardless of insertion order
        times = [5.0, 1.0, 3.0, 2.0, 4.0]
        for t in times:
            self.fes.add(Event(t, Event.ARRIVAL, None))
        popped = [self.fes.next().time for _ in range(len(times))]
        self.assertEqual(popped, sorted(times))

    def test_mixed_event_types_ordered_by_time(self):
        # Event type should not affect ordering, only time matters
        self.fes.add(Event(2.0, Event.COMPLETION, None))
        self.fes.add(Event(1.0, Event.ARRIVAL, None))
        first = self.fes.next()
        self.assertEqual(first.time, 1.0)
        self.assertEqual(first.eventType, Event.ARRIVAL)

    def test_repr_contains_all_times(self):
        # repr should show all events sorted by time
        self.fes.add(Event(2.0, Event.COMPLETION, None))
        self.fes.add(Event(1.0, Event.ARRIVAL, None))
        r = repr(self.fes)
        self.assertIn("1.0", r)
        self.assertIn("2.0", r)


if __name__ == '__main__':
    unittest.main()
