# Attribution

This repository collects historical rune poems, rune kennings, and rune name
meanings for Wurda. Every entry cites an opened source recorded in
`sources/works.yaml`.

## Reference data from Wurda

- `wurdanet/wurda-alphabet`: pinned letter ids recorded in
  `config/alphabet-letters.yaml` (`main` commit
  `62f22acf9f79a0681c7cabaf339b99f6babeb894`, `old-english` branch commit
  `cf2b329b58d8235037eba8572cbb84e2cbd61f2c`). Rune names remain in
  `wurda-alphabet` and are not duplicated here as a second source of truth.
- `wurdanet/wurda-lexicon-data` and English Wiktionary (via Wiktextract, dump
  `2026-10-01`): CC BY-SA 4.0. Used for `gem-pro/...` and `non/...` lexicon
  references and glosses.

## Historical editions

Each historical edition opened for a poem, kenning, or meaning is documented in
`sources/works.yaml` with its full bibliographic details, URL, licence, and
page references. Protected modern editions and translations (including Bruce
Dickins 1915, protected in the EU until the end of 2048) are never copied into
this repository.

## Third-party translations (`third-party/`)

Files under `third-party/` are NOT covered by this repository's CC BY-SA 4.0
licence. They remain the work of their respective authors and are kept in their
own directory with explicit credit, source links, and rights statements.

- `third-party/swedish-en-nordic-animism.yaml`: English translation of the
  Swedish rune poem and its agrarian calendar notes by **Nordic Animism (Rune
  Hjarnø Rasmussen)**. Rights: "© Nordic Animism. Used with permission. Not
  covered by this repository's licence." Source:
  <https://nordicanimism.com/blog/the-swedish-rune-poem-with-rune-prophecies-1>
  (HTTP 404 on 2026-12-26; archived copy:
  <https://web.archive.org/web/20230602213456/https://nordicanimism.com/blog/the-swedish-rune-poem-with-rune-prophecies-1>).

## Separation from Rundata

Scandinavian runic inscription texts live in `wurdanet/wurda-inscriptions` under
ODbL 1.0 and DbCL 1.0. No Rundata transliteration, normalised text, or English
translation is copied into this repository. Inscriptions such as `N A104` are
referenced by id only.

## Code licence

Scripts under `scripts/` are licensed under the Mozilla Public License 2.0
(`LICENSE-MPL-2.0`).
