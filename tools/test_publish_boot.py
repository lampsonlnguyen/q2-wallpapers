"""Validate the shipped boot animations before publication."""
import unittest

from publish_boot import ROOT, prepare


class BootAssetTests(unittest.TestCase):
    def test_shipped_gifs_match_publisher_limits(self):
        paths = sorted(ROOT.glob("*.gif"))
        self.assertTrue(paths, "no boot GIFs found")
        for path in paths:
            with self.subTest(gif=path.name):
                data, preview = prepare(path)
                self.assertEqual(data, path.read_bytes())
                self.assertEqual(len(preview), 94 * 80 * 2)
