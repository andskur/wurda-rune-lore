# Wurda Rune Lore

Curated runic poems, rune kennings, and rune name meanings with sources for Wurda.

This repository keeps open scholarly data separate from credited third-party
translations:

- `poems/`: One YAML file per rune poem (`old-english.yaml`, `norwegian.yaml`,
  `icelandic.yaml`, `swedish.yaml`, `abecedarium-nordmannicum.yaml`).
- `kennings/`: Rune kennings and descriptive expressions from all five rune
  poems, Icelandic poem manuscript variants, and inscription `N A104` (108
  entries: 65 kennings, 43 descriptions). Schema also supports `manuscript`
  sources, `variant_of` links, and `witnesses`.
- `meanings/`: Short meanings of the rune names for Elder Futhark, Younger
  Futhark, and the Anglo-Saxon futhorc, linked by `wurda-alphabet` letter id.
- `sources/`: Central bibliography (`works.yaml`) recording every opened source
  and licence.
- `config/`: Pinned letter id list from `wurdanet/wurda-alphabet`.
- `third-party/`: Credited third-party translations used with permission and not
  covered by this repository's CC BY-SA 4.0 licence (see `ATTRIBUTION.md`).
- `schemas/`: JSON Schema (Draft 2020-12) definitions for every data file.
- `scripts/`: Validation and local check scripts with unit tests.
- `docs/`: Editorial decisions and maintainer review files.
- `reports/`: Comparison and audit reports.

## Licences

- Open data (`poems/`, `kennings/`, `meanings/`, `sources/`, `config/`, `docs/`,
  `reports/`): CC BY-SA 4.0 (`LICENSE`).
- Scripts (`scripts/`): MPL-2.0 (`LICENSE-MPL-2.0`).
- Third-party translations (`third-party/`): © Nordic Animism (Rune Hjarnø
  Rasmussen). Used with permission. Not covered by this repository's licence.
  See `ATTRIBUTION.md` and `third-party/swedish-en-nordic-animism.yaml` for
  links and archived copy.

## Validation and tests

```sh
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```
