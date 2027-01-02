# Editorial and Architectural Decisions

## Licence split and `third-party/` directory

Open curated data (`poems/`, `kennings/`, `meanings/`, `sources/`, `config/`,
`docs/`, `reports/`) is licensed under CC BY-SA 4.0 (`LICENSE`). Scripts under
`scripts/` are licensed under MPL-2.0 (`LICENSE-MPL-2.0`).

The English translation of the Swedish rune poem and its agrarian calendar
notes is by Nordic Animism (Rune Hjarnø Rasmussen), used with permission. The
permission correspondence is held by the maintainer outside this repository. It
remains their work and is not covered by this repository's CC BY-SA 4.0 licence.
It lives in `third-party/swedish-en-nordic-animism.yaml` with
`open_licence: false`, explicit copyright and rights wording, and links to
both the original page and its Wayback Machine snapshot of 2023-06-02 (the live
URL returned HTTP 404 on 2026-12-26).

## Edition text vs normalised text

Every stanza keeps the text printed by the opened edition in `text.edition`
(with `text.edition_label`). When a standard normalised reading is helpful for
lookup or reading, it lives separately in `text.normalised` (with
`text.normalised_basis`). Edition spellings and normalised spellings are never
mixed in the same field.

## Pinned `wurda-alphabet` letter ids

`config/alphabet-letters.yaml` pins letter ids from released `andskur/wurda-alphabet`
`v0.4.0` (`main`, `69629a238f37bf5b134cca3cbd2bbc09b7f7f4e0`): `elder-futhark`,
`younger-futhark.long-branch`, `younger-futhark.short-twig`, `medieval-runes`,
and `anglo-frisian-futhorc`.

Rune names remain owned by `wurda-alphabet` and are not duplicated as a second
source of truth. Stanza runes that have no matching id in `wurda-alphabet` set
`letter_id: null` with a mandatory `unmapped_reason` (for example the Old
English *Ior* stanza and the three Swedish calendar signs).

## Translation policy

English only for now; every translation and meaning is stored under a language
key (`en`) so other languages can be added later.

New Wurda translations (Old English, Norwegian, Icelandic, and *Abecedarium
Nordmannicum*) are written plainly and literally from the old text and
dictionaries, and marked `unreviewed_wurda_translation`. Uncertain lines are
marked with notes and may stay untranslated (`untranslated_uncertain`).

## Kenning vs description rule

The Icelandic rune poem gives three expressions per rune (48 in total), and
inscriptions such as `N A104` give rune kennings. Not every expression is a
kenning in the strict sense. This repository uses one rule:

- `kind: kenning`: two nouns, one of them in the genitive or as the first part
  of a compound, that together stand for the thing, where the base word is not
  itself a plain name of that thing (for example *frænda róg*, "strife of
  kinsfolk", *flæðar viti*, "beacon of the flood-tide", *jórs erfiði*, "toil of
  the horse", or *sótt er barna*, "sickness of children").
- `kind: description`: everything else: an adjective or participle with a noun,
  a single word, a by-name, or a compound whose base word plainly names the
  thing (for example *víðr ketill*, "broad cauldron", *aldingautr*, "ancient
  Gaut", *kaldakorn*, "cold grain", or *lítit tré*, "a little tree").
- `kind_doubtful: true`: kept only where the rule itself leaves a doubt (for
  example *krapadrífa* and *fjón svinkanda*, with an explanation in
  `kind_note`).

Under this rule, the poem and inscription sets hold 108 entries (65 kennings, 43 descriptions, 11 doubtful):

- `kennings/icelandic.yaml`: 48 (29 kennings, 19 descriptions, 1 doubtful).
- `kennings/icelandic-variants.yaml`: 18 (12 kennings, 6 descriptions, 2 doubtful).
- `kennings/n-a104.yaml`: 6 (6 kennings, 0 descriptions, 1 doubtful).
- `kennings/old-english.yaml`: 20 (10 kennings, 10 descriptions, 5 doubtful).
- `kennings/norwegian.yaml`: 10 (5 kennings, 5 descriptions, 1 doubtful).
- `kennings/swedish.yaml`: 5 (3 kennings, 2 descriptions, 1 doubtful).
- `kennings/abecedarium-nordmannicum.yaml`: 1 (0 kennings, 1 description, 0 doubtful).

See `reports/poem-kennings-decisions.md` for every stanza without a phrase and every excluded variant.

## Kenning source kinds, variants, and witnesses

`schemas/kennings.schema.json` accepts three `source_kind` values:

- `poem_stanza`: phrases from the five rune poems (including manuscript variants linked via `variant_of`).
- `inscription`: phrases attested in runic inscriptions (such as `N A104`).
- `manuscript`: phrases from later Icelandic manuscripts, carrying `manuscript_source` (`shelfmark`, `leaf`, `date`, `url`, `reading_status`, optional `second_manuscript`, optional `latin`).

When a later manuscript repeats a phrase already held in `kennings/icelandic.yaml` (or differs only in spelling), it is linked under `witnesses` on that entry instead of being added as a duplicate.

## Separation from Rundata

Scandinavian inscriptions remain in `andskur/wurda-inscriptions` under ODbL 1.0
and DbCL 1.0. Entries for `N A104` reference the inscription by id only and cite
published scholarship rather than copying Rundata text.

## Script choices per poem

Each poem file records the exact `letter_id` mapping chosen from the rune
signs printed in the opened edition. Decisions specific to each poem are added
here when that poem is added.

### Old English Rune Poem (`poems/old-english.yaml`)

- Source: Hickes 1705, vol. I, p. 135 (archive.org `b30454736_0001`, leaf n224).
- Script: `anglo-frisian-futhorc` (from `wurda-alphabet` `v0.4.0`).
- Stanzas 1-27 and 29 map to `fu.feoh` through `fu.yr` and `fu.ear`.
- Stanza 12 (*Ger*) maps to `fu.ger`; Hickes prints the rounded diamond
  manuscript shape (`ᛄ`, variant `fu.ger.manuscript`).
- Stanza 28 (*Ior*, printed as the star rune `ᛡ` with marginal label
  `io / iar`) keeps `letter_id: null` with `unmapped_reason`, because
  `wurda-alphabet` assigns `ᛡ` to `fu.ger` and has no separate `fu.ior` id.
- Hickes's marginal rune names and phonetic values include transposed labels at
  stanzas 20 (`m`) and 24 (`d`) and are likely supplemented from another
  manuscript source; they are recorded as notes separate from the Cotton Otho
  B.x verse text.

### Norwegian, Icelandic, and Swedish Rune Poems (`med.*`)

The three later Nordic rune poems map their 16 rune stanzas to `med.*` in
`medieval-runes` (`med.fe`, `med.ur`, `med.thurs`, `med.os`, `med.reid`,
`med.kaun`, `med.hagall`, `med.naudr`, `med.iss`, `med.ar`, `med.sol`,
`med.tyr`, `med.bjork`, `med.madr`, `med.logr`, `med.yr`). On the Wimmer 1887
page images (pp. 276-286), both the Norwegian and Icelandic poems show medieval
forms including `óss` (`ᚮ`, matching `med.os` rather than `yf-lb.ass`),
`hagall` (`ᚼ`), `nauð` (`ᚿ`), `ár` (`ᛆ`), medieval `sól`, `bjarkan` (`ᛒ`),
`maðr` (`ᛘ`), and `ýr` (`ᛦ`, with Icelandic double-arrow variant in stanza
16). Swedish stanzas 17-19 (the three calendar golden-number signs `ᛮ`, `ᛯ`,
`ᛰ`) have no id in `wurda-alphabet` and carry `letter_id: null` with an
explicit `unmapped_reason`.

Because the Norwegian, Icelandic, and Swedish stanzas use `med.*` rather than
`yf-lb.*`, links from those stanzas to Younger Futhark rune name meanings
(`meanings/younger-futhark.yaml`, keyed by `yf-lb.*`) will go through the
cross-alphabet rune link layer planned in a later task rather than direct id
equality.

### Abecedarium Nordmannicum (`yf-lb.*`)

The *Abecedarium Nordmannicum* (Cod. Sang. 878, p. 321, 9th century) maps all
16 runes to `yf-lb.*` in `younger-futhark.long-branch` in exact manuscript
order (`man` before `lagu`, matching Elder Futhark order), following the
facsimile in Wimmer 1887, p. 236 and Muellenhoff & Scherer 1873, p. 12.
