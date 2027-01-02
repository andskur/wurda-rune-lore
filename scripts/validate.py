#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Validate wurda-rune-lore data files, sources, letter ids, and review status."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

import yaml
from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parent.parent

TRACKER_AND_NAME_RE = re.compile(r"\bS" + r"F-[0-9]+\b|\bAndr" + r"ew\b|\bAndr" + r"ei\b|\bSkurl" + r"atov\b")
EM_DASH = "\u2014"
HYGIENE_DIRS = ("poems", "third-party", "kennings", "meanings", "sources", "docs", "reports", "config")
HYGIENE_FILES = ("README.md", "ATTRIBUTION.md", "CONTRIBUTING.md", "reviewers.yaml")
REVIEWED_STATUSES = {"reviewed_wurda_translation"}


def load_validator(schema_path: pathlib.Path) -> Draft202012Validator:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def load_yaml(path: pathlib.Path, errors: list[str]) -> Any:
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        errors.append(f"{path}: invalid YAML: {exc}")
        return None


def check_schema(
    path: pathlib.Path,
    validator: Draft202012Validator,
    data: Any,
    errors: list[str],
) -> bool:
    file_errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
    for err in file_errors:
        loc = ".".join(str(p) for p in err.path) or "<root>"
        errors.append(f"{path}: {loc}: {err.message}")
    return not file_errors


def check_sources(
    label: str,
    sources: Any,
    works: dict[str, dict[str, Any]],
    errors: list[str],
) -> None:
    if not isinstance(sources, list) or not sources:
        errors.append(f"{label}: missing sources")
        return
    for idx, src in enumerate(sources):
        if not isinstance(src, dict):
            errors.append(f"{label}.sources[{idx}]: source must be a mapping")
            continue
        wid = src.get("work_id")
        if wid not in works:
            errors.append(f"{label}.sources[{idx}]: unknown work_id '{wid}'")
            continue
        work = works[wid]
        cited_via = src.get("cited_via")
        if not work.get("opened", False):
            if not cited_via:
                errors.append(
                    f"{label}.sources[{idx}]: work_id '{wid}' is not opened and has no cited_via"
                )
            elif cited_via not in works:
                errors.append(
                    f"{label}.sources[{idx}]: cited_via '{cited_via}' is unknown"
                )
            elif not works[cited_via].get("opened", False):
                errors.append(
                    f"{label}.sources[{idx}]: cited_via '{cited_via}' is not opened"
                )
        elif cited_via and cited_via not in works:
            errors.append(f"{label}.sources[{idx}]: cited_via '{cited_via}' is unknown")


def check_translation_review(
    label: str,
    translations: Any,
    known_reviewers: set[str],
    errors: list[str],
) -> None:
    if not isinstance(translations, dict):
        return
    for lang, tr in translations.items():
        if not isinstance(tr, dict):
            errors.append(f"{label}.translations.{lang}: must be a mapping")
            continue
        status = tr.get("status")
        if not status:
            errors.append(f"{label}.translations.{lang}: missing status")
            continue
        if status in REVIEWED_STATUSES:
            reviewer = tr.get("reviewed_by")
            if reviewer not in known_reviewers:
                errors.append(
                    f"{label}.translations.{lang}: reviewed_by '{reviewer}' not found in reviewers.yaml"
                )


def check_text_hygiene(root: pathlib.Path, errors: list[str]) -> None:
    targets: list[pathlib.Path] = []
    for name in HYGIENE_FILES:
        p = root / name
        if p.is_file():
            targets.append(p)
    for dname in HYGIENE_DIRS:
        d = root / dname
        if d.is_dir():
            for p in sorted(d.rglob("*")):
                if p.is_file() and p.suffix.lower() in {".yaml", ".yml", ".md", ".txt", ".json"}:
                    targets.append(p)
    for p in targets:
        text = p.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            if TRACKER_AND_NAME_RE.search(line):
                errors.append(f"{p}:{lineno}: contains tracker id or personal name")
            if EM_DASH in line and "edition_verbatim_em_dash" not in line:
                errors.append(f"{p}:{lineno}: contains em dash (U+2014)")


def validate_repo(root: pathlib.Path = ROOT, require_complete: bool = False) -> list[str]:
    errors: list[str] = []

    schemas_dir = root / "schemas"
    reviewers_schema = load_validator(schemas_dir / "reviewers.schema.json")
    alphabet_schema = load_validator(schemas_dir / "alphabet-letters.schema.json")
    works_schema = load_validator(schemas_dir / "works.schema.json")
    poem_schema = load_validator(schemas_dir / "poem.schema.json")
    third_party_schema = load_validator(schemas_dir / "third-party-translation.schema.json")
    kennings_schema = load_validator(schemas_dir / "kennings.schema.json")
    meanings_schema = load_validator(schemas_dir / "meanings.schema.json")

    reviewers_path = root / "reviewers.yaml"
    reviewers_data = load_yaml(reviewers_path, errors)
    known_reviewers: set[str] = set()
    if reviewers_data is not None and check_schema(reviewers_path, reviewers_schema, reviewers_data, errors):
        known_reviewers = set(reviewers_data["reviewers"].keys())

    alphabet_path = root / "config" / "alphabet-letters.yaml"
    alphabet_data = load_yaml(alphabet_path, errors)
    letter_ids: set[str] = set()
    script_letters: dict[str, set[str]] = {}
    if alphabet_data is not None and check_schema(alphabet_path, alphabet_schema, alphabet_data, errors):
        for sid, sdata in alphabet_data["scripts"].items():
            s_set: set[str] = set()
            for entry in sdata["letters"]:
                lid = entry["id"]
                if lid in letter_ids:
                    errors.append(f"{alphabet_path}: duplicate letter id '{lid}'")
                letter_ids.add(lid)
                s_set.add(lid)
            script_letters[sid] = s_set

    works_path = root / "sources" / "works.yaml"
    works_data = load_yaml(works_path, errors)
    works: dict[str, dict[str, Any]] = {}
    if works_data is not None and check_schema(works_path, works_schema, works_data, errors):
        for w in works_data["works"]:
            wid = w["id"]
            if wid in works:
                errors.append(f"{works_path}: duplicate work id '{wid}'")
            works[wid] = w

    # Poems
    poems_dir = root / "poems"
    poem_files = sorted(poems_dir.glob("*.yaml")) if poems_dir.is_dir() else []
    if require_complete and not poem_files:
        errors.append(f"{poems_dir}: no poem YAML files found")

    known_poems: dict[str, list[str]] = {}
    known_stanzas: set[str] = set()
    third_party_refs: list[tuple[str, str, str, list[str]]] = []

    for path in poem_files:
        data = load_yaml(path, errors)
        if data is None or not check_schema(path, poem_schema, data, errors):
            continue
        pid = data["id"]
        if path.stem != pid:
            errors.append(f"{path}: filename stem '{path.stem}' != poem id '{pid}'")
        if pid in known_poems:
            errors.append(f"{path}: duplicate poem id '{pid}'")
        check_sources(f"{path}", data["sources"], works, errors)
        if data["edition"]["work_id"] not in works:
            errors.append(f"{path}: edition.work_id '{data['edition']['work_id']}' unknown")

        stanza_ids: list[str] = []
        seen_orders: set[int] = set()
        for st in data["stanzas"]:
            sid = st["id"]
            if not sid.startswith(f"{pid}."):
                errors.append(f"{path}: stanza id '{sid}' does not start with '{pid}.'")
            if sid in known_stanzas:
                errors.append(f"{path}: duplicate stanza id '{sid}'")
            known_stanzas.add(sid)
            stanza_ids.append(sid)

            order = st["order"]
            if order in seen_orders:
                errors.append(f"{path}: duplicate stanza order {order}")
            seen_orders.add(order)

            for r_idx, rune in enumerate(st["runes"]):
                lid = rune["letter_id"]
                reason = rune["unmapped_reason"]
                if lid is None:
                    if not reason or not reason.strip():
                        errors.append(
                            f"{path}: {sid}.runes[{r_idx}]: letter_id is null with no unmapped_reason"
                        )
                else:
                    if lid not in letter_ids:
                        errors.append(
                            f"{path}: {sid}.runes[{r_idx}]: unknown letter_id '{lid}'"
                        )
                    if reason is not None:
                        errors.append(
                            f"{path}: {sid}.runes[{r_idx}]: unmapped_reason must be null when letter_id is set"
                        )

            check_sources(f"{path}: {sid}", st["sources"], works, errors)
            check_translation_review(f"{path}: {sid}", st["translations"], known_reviewers, errors)

            for lang, tr in st["translations"].items():
                if tr.get("status") == "third_party_permission":
                    tf = tr.get("third_party_file")
                    if tf:
                        third_party_refs.append((str(path), pid, tf, [sid]))

            for n_idx, note in enumerate(st.get("stanza_notes", [])):
                check_sources(f"{path}: {sid}.stanza_notes[{n_idx}]", note["sources"], works, errors)
                if "translations" in note:
                    check_translation_review(
                        f"{path}: {sid}.stanza_notes[{n_idx}]",
                        note["translations"],
                        known_reviewers,
                        errors,
                    )

            for v_idx, var in enumerate(st.get("variants", [])):
                check_sources(f"{path}: {sid}.variants[{v_idx}]", var["sources"], works, errors)

        known_poems[pid] = stanza_ids

    # Third-party translations
    third_party_dir = root / "third-party"
    third_party_files = sorted(third_party_dir.glob("*.yaml")) if third_party_dir.is_dir() else []
    third_party_map: dict[str, dict[str, Any]] = {}
    for path in third_party_files:
        data = load_yaml(path, errors)
        if data is None or not check_schema(path, third_party_schema, data, errors):
            continue
        for req_field in ("credit", "source_url", "rights"):
            val = data.get(req_field)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{path}: missing or empty required '{req_field}'")
        if data.get("open_licence") is not False:
            errors.append(f"{path}: open_licence must be false for third-party translations")
        rel = f"third-party/{path.name}"
        third_party_map[rel] = data
        if data["poem_id"] in known_poems:
            expected_stanzas = set(known_poems[data["poem_id"]])
            got_stanzas = {s["stanza_id"] for s in data["stanzas"]}
            missing = sorted(expected_stanzas - got_stanzas)
            extra = sorted(got_stanzas - expected_stanzas)
            if missing:
                errors.append(f"{path}: missing translations for stanzas {missing}")
            if extra:
                errors.append(f"{path}: unknown stanza ids {extra}")

    for src_path, pid, tf, sids in third_party_refs:
        if tf not in third_party_map:
            errors.append(f"{src_path}: referenced third_party_file '{tf}' not found or invalid")
            continue
        tdata = third_party_map[tf]
        if tdata["poem_id"] != pid:
            errors.append(f"{src_path}: third_party_file '{tf}' has poem_id '{tdata['poem_id']}' != '{pid}'")
        got_stanzas = {s["stanza_id"] for s in tdata["stanzas"]}
        for sid in sids:
            if sid not in got_stanzas:
                errors.append(f"{src_path}: third_party_file '{tf}' missing stanza '{sid}'")

    # Kennings
    kennings_dir = root / "kennings"
    kenning_files = sorted(kennings_dir.glob("*.yaml")) if kennings_dir.is_dir() else []
    if require_complete and not kenning_files:
        errors.append(f"{kennings_dir}: no kenning YAML files found")

    seen_kenning_ids: set[str] = set()
    kenning_meta: dict[str, dict[str, str | None]] = {}
    variant_refs: list[tuple[pathlib.Path, str, str]] = []
    for path in kenning_files:
        data = load_yaml(path, errors)
        if data is None or not check_schema(path, kennings_schema, data, errors):
            continue
        for item in data["items"]:
            kid = item["id"]
            if kid in seen_kenning_ids:
                errors.append(f"{path}: duplicate kenning id '{kid}'")
            seen_kenning_ids.add(kid)
            kenning_meta[kid] = {
                "variant_of": item.get("variant_of"),
                "stanza_id": item.get("stanza_id"),
                "letter_id": item.get("letter_id"),
            }

            if item["source_kind"] == "poem_stanza":
                sid = item["stanza_id"]
                if known_stanzas and sid not in known_stanzas:
                    errors.append(f"{path}: {kid}: unknown stanza_id '{sid}'")

            if item["source_kind"] == "manuscript":
                ms = item.get("manuscript_source") or {}
                if not str(ms.get("shelfmark", "")).strip() or not str(ms.get("leaf", "")).strip():
                    errors.append(f"{path}: {kid}: manuscript_source requires shelfmark and leaf")

            variant_of = item.get("variant_of")
            if variant_of is not None:
                variant_refs.append((path, kid, variant_of))

            for w_idx, wit in enumerate(item.get("witnesses", [])):
                wid = wit.get("work_id")
                if wid not in works:
                    errors.append(f"{path}: {kid}.witnesses[{w_idx}]: unknown work_id '{wid}'")

            lid = item["letter_id"]
            reason = item.get("unmapped_reason")
            if lid is None:
                if not reason or not reason.strip():
                    errors.append(f"{path}: {kid}: letter_id is null with no unmapped_reason")
            elif lid not in letter_ids:
                errors.append(f"{path}: {kid}: unknown letter_id '{lid}'")

            check_sources(f"{path}: {kid}", item["sources"], works, errors)
            check_translation_review(f"{path}: {kid}", item["translations"], known_reviewers, errors)

    for path, kid, target in variant_refs:
        if target not in seen_kenning_ids:
            errors.append(f"{path}: {kid}: variant_of '{target}' does not match any kenning id")
        elif target == kid:
            errors.append(f"{path}: {kid}: variant_of cannot reference itself")
        else:
            tmeta = kenning_meta[target]
            kmeta = kenning_meta[kid]
            if tmeta.get("variant_of") is not None:
                errors.append(
                    f"{path}: {kid}: variant_of target '{target}' cannot itself be a variant (chain or cycle)"
                )
            if kmeta.get("stanza_id") != tmeta.get("stanza_id"):
                errors.append(
                    f"{path}: {kid}: variant_of target '{target}' has stanza_id '{tmeta.get('stanza_id')}' != '{kmeta.get('stanza_id')}'"
                )
            if kmeta.get("letter_id") != tmeta.get("letter_id"):
                errors.append(
                    f"{path}: {kid}: variant_of target '{target}' has letter_id '{tmeta.get('letter_id')}' != '{kmeta.get('letter_id')}'"
                )

    # Meanings
    meanings_dir = root / "meanings"
    meaning_files = sorted(meanings_dir.glob("*.yaml")) if meanings_dir.is_dir() else []
    if require_complete and not meaning_files:
        errors.append(f"{meanings_dir}: no meaning YAML files found")

    for path in meaning_files:
        data = load_yaml(path, errors)
        if data is None or not check_schema(path, meanings_schema, data, errors):
            continue
        sid = data["script_id"]
        if sid not in script_letters:
            errors.append(f"{path}: unknown script_id '{sid}'")
        seen_letters: set[str] = set()
        for entry in data["entries"]:
            lid = entry["letter_id"]
            if lid in seen_letters:
                errors.append(f"{path}: duplicate letter_id '{lid}'")
            seen_letters.add(lid)
            if lid not in letter_ids:
                errors.append(f"{path}: unknown letter_id '{lid}'")
            elif sid in script_letters and lid not in script_letters[sid]:
                errors.append(f"{path}: letter_id '{lid}' does not belong to script '{sid}'")

            check_sources(f"{path}: {lid}", entry["sources"], works, errors)
            for lref in entry["lexicon_refs"]:
                if lref["source_id"] not in works:
                    errors.append(f"{path}: {lid}: unknown lexicon source_id '{lref['source_id']}'")
            for pref in entry["poem_refs"]:
                if known_stanzas and pref not in known_stanzas:
                    errors.append(f"{path}: {lid}: unknown poem_ref '{pref}'")
            for c_idx, comp in enumerate(entry.get("competing_explanations", [])):
                check_sources(
                    f"{path}: {lid}.competing_explanations[{c_idx}]",
                    comp["sources"],
                    works,
                    errors,
                )

        if sid in script_letters:
            missing_letters = sorted(script_letters[sid] - seen_letters)
            if missing_letters:
                errors.append(f"{path}: missing meanings for {sid} letters: {missing_letters}")

    check_text_hygiene(root, errors)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate wurda-rune-lore data files.")
    parser.add_argument(
        "--require-complete",
        action="store_true",
        help="Fail if poems/, kennings/, or meanings/ contains no YAML files.",
    )
    args = parser.parse_args()

    errors = validate_repo(ROOT, require_complete=args.require_complete)
    if errors:
        for line in errors:
            print(f"ERROR: {line}", file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
