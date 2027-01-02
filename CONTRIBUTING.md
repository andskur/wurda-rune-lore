# Contributing

Thank you for helping improve Wurda Rune Lore.

## Rules

- Read old poem texts on page images of the cited edition, never from raw OCR.
- Never copy text, translations, or commentary from protected modern editions
  (such as Dickins 1915) or from unsourced web pages.
- Never copy Rundata text (ODbL 1.0) from `wurdanet/wurda-inscriptions`. Refer
  to inscriptions by id only.
- Never cite a book or article that was not opened. If a claim is known only
  through another work, record `cited_via` pointing to the opened work.
- Never mark a translation as reviewed without an entry in `reviewers.yaml`
  added by the maintainer or with explicit consent.
- Never put tracker ids or maintainer personal names in tracked files, commit
  messages, branch names, tags, or pull request titles.
- Keep texts in plain English, without em dashes.
- Do not use YAML anchors or aliases.

## Checks

```sh
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

## Licences

By contributing open data under `poems/`, `kennings/`, `meanings/`, `sources/`,
`config/`, `docs/`, or `reports/`, you agree to licence it under CC BY-SA 4.0
(`LICENSE`). Contributions under `scripts/` are licensed under MPL-2.0
(`LICENSE-MPL-2.0`). Do not place restricted third-party translations under
open data directories.
