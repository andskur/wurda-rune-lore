#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Unit tests for scripts/validate.py."""

from __future__ import annotations

import pathlib
import shutil
import tempfile
import unittest

import yaml

from validate import ROOT, validate_repo


def copy_base(tmp: pathlib.Path) -> pathlib.Path:
    for rel in ("schemas", "config", "sources", "reviewers.yaml", "README.md", "ATTRIBUTION.md", "CONTRIBUTING.md"):
        src = ROOT / rel
        dst = tmp / rel
        if src.is_dir():
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
    for d in ("poems", "third-party", "kennings", "meanings", "docs", "reports"):
        (tmp / d).mkdir(exist_ok=True)
    return tmp


def make_valid_poem() -> dict:
    return {
        "id": "sample",
        "name": "Sample Poem",
        "language": "Old Norse",
        "date": "test",
        "place": "test",
        "script_id": "younger-futhark.long-branch",
        "manuscripts": [{"id": "ms1", "name": "MS 1", "status": "extant"}],
        "edition": {
            "work_id": "wurda-alphabet",
            "locator": "p. 1",
            "licence": "Public domain",
        },
        "sources": [{"work_id": "wurda-alphabet", "locator": "p. 1"}],
        "stanzas": [
            {
                "id": "sample.1",
                "order": 1,
                "runes": [
                    {
                        "letter_id": "yf-lb.fe",
                        "rune_in_source": "ᚠ",
                        "rune_name_in_source": "fé",
                        "unmapped_reason": None,
                    }
                ],
                "text": {"edition": "Fé er frænda róg", "edition_label": "sample"},
                "translations": {
                    "en": {
                        "text": "Wealth is strife of kin",
                        "status": "unreviewed_wurda_translation",
                    }
                },
                "sources": [{"work_id": "wurda-alphabet", "locator": "p. 1"}],
            }
        ],
    }


def write_yaml(path: pathlib.Path, data: object) -> None:
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


class ValidateRepoTests(unittest.TestCase):
    def test_real_repo_validates(self) -> None:
        self.assertEqual(validate_repo(ROOT), [])

    def test_valid_poem_passes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            write_yaml(tmp / "poems" / "sample.yaml", make_valid_poem())
            self.assertEqual(validate_repo(tmp), [])

    def test_missing_source_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            poem = make_valid_poem()
            poem["stanzas"][0]["sources"] = []
            write_yaml(tmp / "poems" / "sample.yaml", poem)
            errs = validate_repo(tmp)
            self.assertTrue(any("sources" in e for e in errs), errs)

    def test_unopened_work_without_cited_via_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            works = yaml.safe_load((tmp / "sources" / "works.yaml").read_text(encoding="utf-8"))
            works["works"].append(
                {
                    "id": "closed-book",
                    "title": "Closed Book",
                    "author": "Author",
                    "year": 1999,
                    "publication": "Press",
                    "url": None,
                    "licence": "All rights reserved",
                    "opened": False,
                }
            )
            write_yaml(tmp / "sources" / "works.yaml", works)
            poem = make_valid_poem()
            poem["stanzas"][0]["sources"] = [{"work_id": "closed-book", "locator": "p. 5"}]
            write_yaml(tmp / "poems" / "sample.yaml", poem)
            errs = validate_repo(tmp)
            self.assertTrue(any("not opened" in e for e in errs), errs)

            poem["stanzas"][0]["sources"] = [
                {"work_id": "closed-book", "locator": "p. 5", "cited_via": "wurda-alphabet"}
            ]
            write_yaml(tmp / "poems" / "sample.yaml", poem)
            self.assertEqual(validate_repo(tmp), [])

    def test_null_letter_without_reason_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            poem = make_valid_poem()
            poem["stanzas"][0]["runes"][0]["letter_id"] = None
            poem["stanzas"][0]["runes"][0]["unmapped_reason"] = None
            write_yaml(tmp / "poems" / "sample.yaml", poem)
            errs = validate_repo(tmp)
            self.assertTrue(any("unmapped_reason" in e for e in errs), errs)

    def test_unknown_letter_id_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            poem = make_valid_poem()
            poem["stanzas"][0]["runes"][0]["letter_id"] = "fu.doesnotexist"
            write_yaml(tmp / "poems" / "sample.yaml", poem)
            errs = validate_repo(tmp)
            self.assertTrue(any("unknown letter_id" in e for e in errs), errs)

    def test_translation_missing_status_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            poem = make_valid_poem()
            del poem["stanzas"][0]["translations"]["en"]["status"]
            write_yaml(tmp / "poems" / "sample.yaml", poem)
            errs = validate_repo(tmp)
            self.assertTrue(any("status" in e for e in errs), errs)

    def test_reviewed_without_reviewer_registry_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            poem = make_valid_poem()
            poem["stanzas"][0]["translations"]["en"] = {
                "text": "Wealth is strife of kin",
                "status": "reviewed_wurda_translation",
                "reviewed_by": "ghost",
                "reviewed_date": "2026-12-26",
            }
            write_yaml(tmp / "poems" / "sample.yaml", poem)
            errs = validate_repo(tmp)
            self.assertTrue(any("not found in reviewers.yaml" in e for e in errs), errs)

    def test_disputed_meaning_requires_two_proposals(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            write_yaml(
                tmp / "meanings" / "elder-futhark.yaml",
                {
                    "script_id": "elder-futhark",
                    "alphabet_note": "test",
                    "entries": [
                        {
                            "letter_id": "elder.pertho",
                            "status": "disputed",
                            "meanings": {"en": {"gloss": None}},
                            "lexicon_refs": [],
                            "poem_refs": [],
                            "competing_explanations": [
                                {
                                    "proposal": "pear tree",
                                    "proposed_by": "someone",
                                    "sources": [{"work_id": "wurda-alphabet"}],
                                }
                            ],
                            "sources": [{"work_id": "wurda-alphabet"}],
                        }
                    ],
                },
            )
            errs = validate_repo(tmp)
            self.assertTrue(any("competing_explanations" in e or "too short" in e for e in errs), errs)

    def test_missing_letters_in_meanings_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            write_yaml(
                tmp / "meanings" / "elder-futhark.yaml",
                {
                    "script_id": "elder-futhark",
                    "alphabet_note": "test",
                    "entries": [
                        {
                            "letter_id": "elder.fehu",
                            "status": "reconstructed",
                            "meanings": {"en": {"gloss": "cattle, wealth"}},
                            "lexicon_refs": [],
                            "poem_refs": [],
                            "sources": [{"work_id": "wurda-alphabet"}],
                        }
                    ],
                },
            )
            errs = validate_repo(tmp)
            self.assertTrue(any("missing meanings" in e for e in errs), errs)

    def test_em_dash_and_tracker_id_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            (tmp / "docs" / "note.md").write_text("Bad \u2014 dash and S" + "F-999.\n", encoding="utf-8")
            errs = validate_repo(tmp)
            self.assertTrue(any("em dash" in e for e in errs), errs)
            self.assertTrue(any("tracker id" in e for e in errs), errs)

    def test_third_party_requires_credit_link_and_rights(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            base_tp = {
                "id": "sample-en",
                "poem_id": "sample",
                "language": "en",
                "rights": "© Author. Used with permission. Not covered by this repository's licence.",
                "open_licence": False,
                "credit": "Author Name",
                "source_url": "https://example.org/poem",
                "stanzas": [
                    {
                        "stanza_id": "sample.1",
                        "text": "Sample translation.",
                        "status": "third_party_permission",
                    }
                ],
            }
            for field in ("credit", "source_url", "rights"):
                bad = dict(base_tp)
                del bad[field]
                write_yaml(tmp / "third-party" / "sample-en.yaml", bad)
                errs = validate_repo(tmp)
                self.assertTrue(any(field in e for e in errs), (field, errs))

                blank = dict(base_tp)
                blank[field] = "   "
                write_yaml(tmp / "third-party" / "sample-en.yaml", blank)
                errs = validate_repo(tmp)
                self.assertTrue(any(field in e for e in errs), (field, errs))

            write_yaml(tmp / "third-party" / "sample-en.yaml", base_tp)
            self.assertEqual(validate_repo(tmp), [])

    def test_manuscript_kenning_schema_and_refs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            ms_file = {
                "source_group": "test-ms",
                "source_kind": "manuscript",
                "items": [
                    {
                        "id": "ms.1",
                        "source_kind": "manuscript",
                        "letter_id": "med.fe",
                        "manuscript_source": {
                            "shelfmark": "JS 43 4to",
                            "leaf": "196v",
                            "date": "1660-1680",
                            "url": "https://handrit.is/manuscript/view/is/JS04-0043",
                            "reading_status": "verified_two_readings",
                            "latin": "exemplum",
                        },
                        "expression": {
                            "edition": "dæmi",
                            "normalised": "dæmi",
                            "manuscript": "JS 43 4to, 196v",
                        },
                        "kind": "kenning",
                        "kind_doubtful": False,
                        "translations": {
                            "en": {
                                "literal": "example",
                                "status": "unreviewed_wurda_translation",
                            }
                        },
                        "words": [],
                        "sources": [{"work_id": "wurda-alphabet", "locator": "196v"}],
                    }
                ],
            }
            write_yaml(tmp / "kennings" / "test-ms.yaml", ms_file)
            self.assertEqual(validate_repo(tmp), [])

            bad = dict(ms_file)
            bad_item = dict(ms_file["items"][0])
            del bad_item["manuscript_source"]
            bad["items"] = [bad_item]
            write_yaml(tmp / "kennings" / "test-ms.yaml", bad)
            self.assertTrue(any("manuscript_source" in e for e in validate_repo(tmp)))

    def test_variant_of_and_witnesses_validation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = copy_base(pathlib.Path(td))
            write_yaml(tmp / "poems" / "sample.yaml", make_valid_poem())
            base = {
                "source_group": "sample-poem",
                "source_kind": "poem_stanza",
                "items": [
                    {
                        "id": "sample.1.1",
                        "source_kind": "poem_stanza",
                        "stanza_id": "sample.1",
                        "letter_id": "yf-lb.fe",
                        "expression": {"edition": "frænda róg", "normalised": "frænda róg"},
                        "kind": "kenning",
                        "kind_doubtful": False,
                        "witnesses": [
                            {
                                "shelfmark": "JS 43 4to",
                                "leaf": "193v",
                                "as_written": "frænda rögur",
                                "work_id": "wurda-alphabet",
                                "locator": "193v",
                            }
                        ],
                        "translations": {
                            "en": {
                                "literal": "strife of kinsfolk",
                                "status": "unreviewed_wurda_translation",
                            }
                        },
                        "words": [],
                        "sources": [{"work_id": "wurda-alphabet", "locator": "p. 1"}],
                    },
                    {
                        "id": "sample.1.1.var.1",
                        "source_kind": "poem_stanza",
                        "stanza_id": "sample.1",
                        "variant_of": "sample.1.1",
                        "letter_id": "yf-lb.fe",
                        "expression": {
                            "edition": "fyrða gaman",
                            "normalised": "fyrða gaman",
                            "manuscript": "AM 461 12mo",
                        },
                        "kind": "kenning",
                        "kind_doubtful": False,
                        "translations": {
                            "en": {
                                "literal": "joy of men",
                                "status": "unreviewed_wurda_translation",
                            }
                        },
                        "words": [],
                        "sources": [{"work_id": "wurda-alphabet", "locator": "p. 1"}],
                    },
                ],
            }
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertEqual(validate_repo(tmp), [])

            base["items"][1]["variant_of"] = "missing.9.9"
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertTrue(any("variant_of" in e for e in validate_repo(tmp)))

            # Cycle (A -> B -> A)
            base["items"][0]["variant_of"] = "sample.1.1.var.1"
            base["items"][1]["variant_of"] = "sample.1.1"
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertTrue(any("chain or cycle" in e for e in validate_repo(tmp)))

            # Chain (C -> B -> A)
            del base["items"][0]["variant_of"]
            var2 = dict(base["items"][1])
            var2["id"] = "sample.1.1.var.2"
            var2["variant_of"] = "sample.1.1.var.1"
            base["items"].append(var2)
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertTrue(any("chain or cycle" in e for e in validate_repo(tmp)))
            base["items"].pop()

            # Cross-letter target
            base["items"][1]["letter_id"] = "yf-lb.ur"
            base["items"][1]["variant_of"] = "sample.1.1"
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertTrue(any("letter_id" in e for e in validate_repo(tmp)))
            base["items"][1]["letter_id"] = "yf-lb.fe"

            # Cross-stanza target
            base["items"][1]["stanza_id"] = "sample.2"
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertTrue(any("stanza_id" in e for e in validate_repo(tmp)))
            base["items"][1]["stanza_id"] = "sample.1"

            # Non-https witness URL
            base["items"][0]["witnesses"][0]["url"] = "http://example.com"
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertTrue(any("url" in e or "https://" in e for e in validate_repo(tmp)))
            del base["items"][0]["witnesses"][0]["url"]

            # Unknown witness work_id
            base["items"][0]["witnesses"][0]["work_id"] = "no-such-work"
            write_yaml(tmp / "kennings" / "sample.yaml", base)
            self.assertTrue(any("unknown work_id" in e for e in validate_repo(tmp)))


if __name__ == "__main__":
    unittest.main()
