# Wurda Rune Lore

Curated runic poems, rune kennings, and rune name meanings with sources for Wurda.

This repository keeps open scholarly data separate from permission-only app
translations:

- `poems/`: One YAML file per rune poem (`old-english.yaml`, `norwegian.yaml`,
  `icelandic.yaml`, `swedish.yaml`, `abecedarium-nordmannicum.yaml`).
- `kennings/`: Rune kennings and descriptive expressions from the Icelandic rune
  poem and inscription `N A104`.
- `meanings/`: Short meanings of the rune names for Elder Futhark, Younger
  Futhark, and the Anglo-Saxon futhorc, linked by `wurda-alphabet` letter id.
- `sources/`: Central bibliography (`works.yaml`) recording every opened source
  and licence.
- `config/`: Pinned letter id list from `andskur/wurda-alphabet`.
- `restricted/`: Permission-only translations for Wurda apps, excluded from open
  data releases (see `ATTRIBUTION.md`).
- `schemas/`: JSON Schema (Draft 2020-12) definitions for every data file.
- `scripts/`: Validation and local check scripts with unit tests.
- `docs/`: Editorial decisions and maintainer review files.
- `reports/`: Comparison and audit reports.

## Licences

- Open data (`poems/`, `kennings/`, `meanings/`, `sources/`, `config/`, `docs/`,
  `reports/`): CC BY-SA 4.0 (`LICENSE`).
- Scripts (`scripts/`): MPL-2.0 (`LICENSE-MPL-2.0`).
- Restricted translations (`restricted/`): no open licence; used with permission
  for Wurda apps only, excluded from open data releases.

## Validation and tests

```sh
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```
