"""Constant-memory diagnostics for camera frame transport."""


class StreamStats:
    """Summarises delivery health from frame sequence numbers and arrival times.

    A repeated sequence number is a duplicate. A decrease is treated as a
    source restart: it counts as one reset and as a new unique delivery.
    """

    STALL_SECONDS = 1.0

    def __init__(self):
        self._frames = 0
        self._duplicates = 0
        self._skipped = 0
        self._resets = 0
        self._max_gap = 0.0
        self._last_sequence = None
        self._first_time = None
        self._last_time = None

    def add(self, sequence, now):
        """Record one delivery at monotonic time `now`, in seconds."""
        if self._last_sequence is None:
            self._first_time = now
        elif sequence == self._last_sequence:
            self._duplicates += 1
            return
        else:
            if sequence < self._last_sequence:
                self._resets += 1
            else:
                self._skipped += sequence - self._last_sequence - 1
            self._max_gap = max(self._max_gap, now - self._last_time)

        self._frames += 1
        self._last_sequence = sequence
        self._last_time = now

    def report(self, now):
        """Return a JSON-serialisable snapshot as of monotonic time `now`."""
        return {
            "frames": self._frames,
            "duplicates": self._duplicates,
            "skipped": self._skipped,
            "resets": self._resets,
            "fps": self._fps(),
            "max_gap_ms": self._max_gap * 1000.0,
            "stalled": self._is_stalled(now),
        }

    def _fps(self):
        if self._frames < 2:
            return 0.0
        elapsed = self._last_time - self._first_time
        return (self._frames - 1) / elapsed if elapsed > 0 else 0.0

    def _is_stalled(self, now):
        if self._last_time is None:
            return True
        return now - self._last_time >= self.STALL_SECONDS
