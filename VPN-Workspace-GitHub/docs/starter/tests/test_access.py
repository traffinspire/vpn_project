import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone

from access import Grant, can_connect

T = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)
G = Grant("alice", "phone", T)
NOW = T - timedelta(seconds=1)


class AccessTest(unittest.TestCase):
    def test_active(self):
        self.assertTrue(can_connect(G, "alice", "phone", NOW))

    def test_missing(self):
        self.assertFalse(can_connect(None, "alice", "phone", NOW))

    def test_another_owner(self):
        self.assertFalse(can_connect(G, "bob", "phone", NOW))

    def test_another_device(self):
        self.assertFalse(can_connect(G, "alice", "laptop", NOW))

    def test_revoked(self):
        self.assertFalse(can_connect(replace(G, revoked=True), "alice", "phone", NOW))

    def test_exact_expiry(self):
        self.assertFalse(can_connect(G, "alice", "phone", T))

    def test_expired(self):
        self.assertFalse(can_connect(G, "alice", "phone", T + timedelta(seconds=1)))

    def test_same_instant_different_offset(self):
        local = T.astimezone(timezone(timedelta(hours=3)))
        self.assertFalse(can_connect(G, "alice", "phone", local))

    def test_naive_times(self):
        self.assertFalse(can_connect(G, "alice", "phone", NOW.replace(tzinfo=None)))
        naive = replace(G, expires_at=T.replace(tzinfo=None))
        self.assertFalse(can_connect(naive, "alice", "phone", NOW))

    def test_blank_identity(self):
        self.assertFalse(can_connect(replace(G, owner=" "), " ", "phone", NOW))
        self.assertFalse(can_connect(replace(G, device=""), "alice", "", NOW))
