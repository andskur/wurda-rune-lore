# SPDX-License-Identifier: MPL-2.0
"""Unit tests for scripts/check_similarity.py using synthetic strings only."""

from __future__ import annotations

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_similarity as cs  # noqa: E402


class SimilarityTests(unittest.TestCase):
    def test_flags_copied_substantive_line(self) -> None:
        items = [{"poem_id": "old-english", "stanza_id": "old-english.1", "text": "Silver brings comfort to every citizen wandering far across mountain passes."}]
        old_map = {"old-english.1": "Silver brings comfort to every citizen wandering far across mountain passes."}
        flagged, trivial = cs.check_items(items, old_app_map=old_map)
        self.assertEqual(len(flagged), 1)
        self.assertEqual(len(trivial), 0)

    def test_allows_distinct_paraphrase(self) -> None:
        items = [{"poem_id": "norwegian", "stanza_id": "norwegian.1", "text": "Property sparks disputes among relatives; the wolf matures inside the woodland."}]
        old_map = {"norwegian.1": "Coins make trouble for kinsmen, and wolves inhabit deep forests."}
        flagged, trivial = cs.check_items(items, old_app_map=old_map)
        self.assertEqual(flagged, [])
        self.assertEqual(trivial, [])

    def test_short_line_goes_to_trivial(self) -> None:
        items = [{"poem_id": "abecedarium-nordmannicum", "stanza_id": "abecedarium-nordmannicum.1", "text": "Write livestock first."}]
        old_map = {"abecedarium-nordmannicum.1": "Write livestock first."}
        flagged, trivial = cs.check_items(items, old_app_map=old_map)
        self.assertEqual(flagged, [])
        self.assertEqual(len(trivial), 1)

    def test_dickins_ngram_detection(self) -> None:
        items = [{"poem_id": "icelandic", "stanza_id": "icelandic.1", "text": "Gold causes bright quarrels among greedy brothers across cold fjords."}]
        corpus = cs.tokenize("something else entirely then bright quarrels among greedy brothers after that")
        flagged, _ = cs.check_items(items, dickins_sections={"icelandic": corpus})
        self.assertEqual(len(flagged), 1)
        self.assertEqual(flagged[0]["dickins_ngram"], 5)


if __name__ == "__main__":
    unittest.main()
