"""Boundary checks for public data, complete pagination, and preserving the cache."""
from io import StringIO
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import refresh_activity as activity


def repository(number, **overrides):
    value = dict(id=number, name=f"project-{number}", owner={"login": "mateocabanal"},
                 private=False, fork=False, archived=False, disabled=False,
                 pushed_at="2026-12-01T12:00:00Z", language="Rust")
    value.update(overrides)
    return value


class ActivityBoundaries(unittest.TestCase):
    def test_public_scope_excludes_private_forks_profile_and_other_owners(self):
        repositories = [repository(1), repository(2, private=True), repository(3, fork=True),
                        repository(4, name="mateocabanal"), repository(5, archived=True),
                        repository(6, owner={"login": "another-user"})]
        snapshot = activity.summarize("mateocabanal", repositories)
        self.assertEqual(snapshot["public_originals"], 2)
        self.assertEqual([r["name"] for r in snapshot["recent_pushes"]], ["project-1"])

    def test_repository_beyond_the_first_page_is_included(self):
        pages = [StringIO(json.dumps([repository(i, fork=True) for i in range(100)])),
                 StringIO(json.dumps([repository(101)]))]
        with patch.object(activity, "urlopen", side_effect=pages) as request:
            snapshot = activity.summarize("mateocabanal", activity.fetch_repositories("mateocabanal"))
        self.assertEqual(snapshot["public_originals"], 1)
        self.assertEqual(snapshot["recent_pushes"][0]["name"], "project-101")
        self.assertEqual(request.call_count, 2)
        self.assertIn("page=2", request.call_args_list[1].args[0].full_url)

    def test_failed_refresh_preserves_the_last_good_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "activity.json"
            original = b'{"last_good":true}\n'
            destination.write_bytes(original)
            pages = [StringIO(json.dumps([repository(i) for i in range(100)])), URLError("page two offline")]
            with patch.object(sys, "argv", ["refresh_activity.py", "--output", str(destination)]), \
                 patch.object(activity, "urlopen", side_effect=pages):
                self.assertEqual(activity.main(), 1)
            self.assertEqual(destination.read_bytes(), original)

    def test_unchanged_snapshot_is_not_rewritten(self):
        snapshot = activity.summarize("mateocabanal", [repository(1)])
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "activity.json"
            self.assertTrue(activity.write_if_changed(destination, snapshot))
            original_time = destination.stat().st_mtime_ns
            self.assertFalse(activity.write_if_changed(destination, snapshot))
            self.assertEqual(destination.stat().st_mtime_ns, original_time)

    def test_unknown_visibility_fails_instead_of_becoming_public(self):
        data = repository(1)
        del data["private"]
        with self.assertRaises(ValueError):
            activity.summarize("mateocabanal", [data])


if __name__ == "__main__":
    unittest.main()
