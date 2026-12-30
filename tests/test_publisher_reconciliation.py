"""Synthetic, offline contract example; not a provider adapter or live test."""
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    request_id: str
    destination: str
    state: str
    permalink: str = ""


class MockPublisher:
    def __init__(self, *, timeout=False, lookup="exact", state="published"):
        self.timeout = timeout
        self.lookup = lookup
        self.state = state
        self.writes = 0
        self.posts = []

    def write(self, request_id, destination):
        self.writes += 1
        link = f"https://example.invalid/posts/{self.writes}" if self.state == "published" else ""
        record = Record(request_id, destination, self.state, link)
        self.posts.append(record)
        if self.timeout:
            self.timeout = False
            raise TimeoutError("response lost after acceptance")
        return record

    def read(self, request_id, destination):
        if self.lookup == "unavailable":
            raise TimeoutError("lookup unavailable")
        if self.lookup == "missing":
            return []
        if self.lookup == "wrong_id":
            return [Record("other", destination, "published", self.posts[0].permalink)]
        if self.lookup == "wrong_destination":
            return [Record(request_id, "other", "published", self.posts[0].permalink)]
        matches = [p for p in self.posts if (p.request_id, p.destination) == (request_id, destination)]
        if self.lookup == "ambiguous":
            return matches + [Record(request_id, destination, "published", "https://example.invalid/posts/other")]
        if self.lookup == "latest_only":
            return matches[-1:]
        return matches

    def verify_permalink(self, record):
        # A simulated destination read, not an HTTP request or URL-shape check.
        return self.lookup != "unverified_link" and record in self.posts and bool(record.permalink)


def reconcile(mock, approved):
    """Model one approved attempt, including a lost write response."""
    if not approved:
        return "approval_required", None
    request_id, destination = approved
    try:
        mock.write(request_id, destination)
    except TimeoutError:
        pass  # Outcome unknown: do not repeat the write.
    try:
        records = mock.read(request_id, destination)
        if len(records) != 1:
            return "needs_review", None
        record = records[0]
        if (record.request_id, record.destination) != (request_id, destination):
            return "needs_review", None
        if record.state in {"queued", "scheduled"}:
            return "scheduled_unverified", None
        if record.state == "published" and mock.verify_permalink(record):
            return "published_verified", record.permalink
    except TimeoutError:
        pass
    return "needs_review", None


class PublisherReconciliationTest(unittest.TestCase):
    approved = ("synthetic-request-001", "synthetic-destination")

    def check_case(self, expected, *, approved=True, **options):
        mock = MockPublisher(**options)
        status, permalink = reconcile(mock, self.approved if approved else None)
        self.assertEqual(status, expected)
        self.assertEqual((mock.writes, len(mock.posts)), (1, 1) if approved else (0, 0))
        self.assertEqual(permalink, mock.posts[0].permalink if expected == "published_verified" else None)

    def test_no_approval(self):
        self.check_case("approval_required", approved=False)

    def test_normal_published(self):
        self.check_case("published_verified")

    def test_timeout_published(self):
        self.check_case("published_verified", timeout=True)

    def test_timeout_lookup_unavailable(self):
        self.check_case("needs_review", timeout=True, lookup="unavailable")

    def test_timeout_no_match(self):
        self.check_case("needs_review", timeout=True, lookup="missing")

    def test_timeout_wrong_request(self):
        self.check_case("needs_review", timeout=True, lookup="wrong_id")

    def test_timeout_wrong_destination(self):
        self.check_case("needs_review", timeout=True, lookup="wrong_destination")

    def test_timeout_multiple_results(self):
        self.check_case("needs_review", timeout=True, lookup="ambiguous")

    def test_timeout_scheduled(self):
        for state in ("queued", "scheduled"):
            with self.subTest(state=state):
                self.check_case("scheduled_unverified", timeout=True, state=state)

    def test_permalink_not_verified(self):
        self.check_case("needs_review", timeout=True, lookup="unverified_link")

    def test_negative_control_blind_retry_can_hide_duplicate(self):
        mock = MockPublisher(timeout=True, lookup="latest_only")
        with self.assertRaises(TimeoutError):
            mock.write(*self.approved)
        mock.write(*self.approved)  # Deliberately unsafe negative control.
        records = mock.read(*self.approved)
        self.assertEqual(len(records), 1)
        self.assertTrue(mock.verify_permalink(records[0]))
        self.assertEqual((mock.writes, len(mock.posts)), (2, 2))


if __name__ == "__main__":
    unittest.main()
