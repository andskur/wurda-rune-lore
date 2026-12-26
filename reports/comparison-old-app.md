# Comparison Against the Old App

This report records every material difference between the curated data in `wurda-rune-lore` and the old app files (`Runatal/Assets/RunePoems.json` and `Runatal/Assets/ElderFuthark.json`). The old app names no sources, carries unattributed translations (closely matching Bruce Dickins 1915 for Old English, Norwegian, and Icelandic), and contains copying and mapping errors. The Swedish English translation by Nordic Animism (Rune Hjarnø Rasmussen) is kept separately in `third-party/swedish-en-nordic-animism.yaml` (not covered by this repository's licence).

## Sources and Edition Limits

- **Old English**: George Hickes, *Thesaurus* I (1705), p. 135 (`archive.org` `b30454736_0001`, leaf `n224`). Sole witness after the 1731 Cotton Library fire.
- **Norwegian and Icelandic**: Ludvig F. A. Wimmer, *Die Runenschrift* (1887), pp. 275-288 (`archive.org` `dierunenschrif00wimm`, leaves `n302`-`n315`). Kristian Kalund's *Smastykker* (1884-1891) was not found openly digitized online and is marked `opened: false`, cited only via Wimmer 1887 and Senra Silva 2010.
- **Swedish**: Emil Schnippel (1883), pp. 26 and 124 (MDZ `bsb00028567`, reproducing Stiernhielm 1685 *Anticluverius*), and P. C. Molhuysen (1908), DBNL (printing N. A. Granius's incomplete letter of 12 Feb. 1600, which ends at stanza 14 and omits stanzas 13 and 15-19). English wording is kept separately in `third-party/swedish-en-nordic-animism.yaml` from the Wayback Machine snapshot of 2023-06-02 (the live URL returned HTTP 404 on 2026-12-26).
- **Abecedarium Nordmannicum**: Not present in the old app at all. Added from Muellenhoff & Scherer (1873), section V, p. 12 and pp. 283-285 (`archive.org` `denkmlerdeutsc00mluoft`), cross-checked with Wimmer (1887), pp. 235-237.
- **Comparison target**: Local read-only check of `Runatal/Assets/RunePoems.json` and `ElderFuthark.json`. Neither old-app text nor Dickins 1915 text is committed to this repository.

## Major Structural and Copying Errors in the Old App

1. **Swedish stanza 11 (Sol) copied stanza 10's English translation verbatim.** The old app duplicates the preceding stanza's English line instead of translating stanza 11. Settled by Schnippel 1883 p. 124 no. 11, Molhuysen 1908 p. 36, and the Nordic Animism 2023-06-02 snapshot (stored in `third-party/swedish-en-nordic-animism.yaml`).
2. **Swedish stanza 12 (Tyr) dropped its opening word.** The old app omits the rune name word before `i Vatŭm ledast`. Settled by Molhuysen 1908 p. 36 and Schnippel 1883 p. 124 no. 12.
3. **Icelandic stanza 13 note 2 mistranslates `viðr` ('wood, tree') as 'an escape'.** The old app's English appears to be a pivot error through Russian (where *pobeg* means both 'shoot/sprout' and 'escape'). Settled by Wimmer 1887 p. 287 (AM 687 d 4to p. 3): `Flos er blóm, blóm er viðr, viðr er bjarkan, bjarkan er rúnastafr`.
4. **Norwegian stanza 16 (yr) drops the first letter of 'Yew'.** The old app reads `ew is the greenest tree` and tags the stanza with Elder Futhark `ᛉ` instead of `ᛦ` (`med.yr`). Settled by Wimmer 1887 p. 279.
5. **Old English stanzas 25-29 have no `runes` array (`None`).** The old app knows only the 24 Elder Futhark signs and leaves `ac`, `æsc`, `yr`, `ior`, and `ear` unmapped. In `wurda-rune-lore`, `ac`, `æsc`, `yr`, and `ear` map to `fu.ac`, `fu.aesc`, `fu.yr`, and `fu.ear`. Stanza 28 (*Ior*, printed `ᛡ` by Hickes 1705 p. 135) has `letter_id: null` with an explicit `unmapped_reason` because `wurda-alphabet` assigns `ᛡ` to `fu.ger`.
6. **Elder Futhark `ᛈ` (*perþō*) glossed as 'stone, rock, hide' with no source.** Excluded in `meanings/elder-futhark.yaml`, which marks `elder.pertho` as `disputed` and notes that Old English `peorð` is a hapax legomenon (Senra Silva 2010, p. 110; Hickes 1705, p. 135).
7. **Elder Futhark `ᛉ` (*algiz*) glossed as 'protect, elk'.** Primary witnesses support 'elk' / 'elk-sedge' (Wimmer 1887, pp. 132-133), not 'protect'.
8. **Rune-row mismatch across Younger Futhark / medieval poems.** The old app tags Norwegian 16 with `ᛉ` and Swedish 10, 11, 15, 16 with Elder Futhark `ᛃ`, `ᛊ`, `ᛗ`, `ᛉ`, and omits signs for Swedish 17-19 (`ᛮ`, `ᛯ`, `ᛰ`).
9. **Icelandic stanza 10 (`ár`) missing the second `ok`.** The old app omits `ok` between `gott sumar` and `algróinn akr`, turning a three-part stanza into two parts on splitting. Wimmer 1887 p. 284 prints both conjunctions.

## Old English Rune Poem (29 stanzas)

All 29 stanzas were re-transcribed visually from Hickes 1705 p. 135 (leaf `n224`). Unlike the old app, which silently normalizes spellings and prints no source:

- **Rune mappings**: Stanzas 1-27 and 29 map to `fu.*`. The old app omits `runes` entirely on stanzas 25-29 (`ac`, `æsc`, `yr`, `ior`, `ear`).
- **Transposed margin labels**: Hickes transposes `d` and `m` marginalia on stanzas 20 (`mann`) and 24 (`dæg`), recorded in `poems/old-english.yaml`.
- **Preserved Hickes print spellings** (versus silent normalization in the old app): `mæne`, `anfen-gys`, `ne bruceþ`, `ofer cealdunge metum`, `ge poruht` (verified on close-up crop), `treop`, `plancum`, `seccard` (for `secg eard`, per Wimmer 1887 p. 132), `se mannum`, `on blode`, `fyrd geacepa`, `ceoran`. Note also that Hickes's marginal rune names may have been supplied separately from the burned manuscript.
- **Translation independence**: All 29 English translations are new Wurda translations marked `unreviewed_wurda_translation`, checked locally with `scripts/check_similarity.py` against Dickins 1915 and the old app; plain literal phrasing is kept whenever accuracy requires it.

### Per-stanza Old English check

- **old-english.1** (`fu.feoh`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.2** (`fu.ur`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.3** (`fu.thorn`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.4** (`fu.os`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.5** (`fu.rad`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.6** (`fu.cen`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.7** (`fu.gyfu`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.8** (`fu.wynn`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.9** (`fu.haegl`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.10** (`fu.nyd`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.11** (`fu.is`): Hickes reads `ge poruht` (checked on image crop).
- **old-english.12** (`fu.ger`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.13** (`fu.eoh`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.14** (`fu.peorth`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.15** (`fu.eolhx`): Hickes reads `seccard` (for `secg eard`).
- **old-english.16** (`fu.sigel`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.17** (`fu.tir`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.18** (`fu.beorc`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.19** (`fu.eh`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.20** (`fu.mann`): Hickes margin transposes d/m.
- **old-english.21** (`fu.lagu`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.22** (`fu.ing`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.23** (`fu.ethel`): re-read from Hickes 1705 p. 135; new literal Wurda translation.
- **old-english.24** (`fu.daeg`): Hickes margin transposes d/m.
- **old-english.25** (`fu.ac`): old app lacks `runes` field.
- **old-english.26** (`fu.aesc`): old app lacks `runes` field.
- **old-english.27** (`fu.yr`): old app lacks `runes` field.
- **old-english.28** (`unmapped (null)`): old app lacks `runes` field; Hickes prints `ᛡ` with labels `io / iar`; left unmapped because `wurda-alphabet` assigns `ᛡ` to `fu.ger`.
- **old-english.29** (`fu.ear`): old app lacks `runes` field.

## Norwegian Rune Poem (16 stanzas)

Settled from Wimmer 1887 pp. 275-280 (leaves `n302`-`n307`). All 16 stanzas map to `med.*` (`medieval-runes`), with cross-alphabet linkage to Younger Futhark handled in `meanings/younger-futhark.yaml`. The old app omits all source citations and uses Dickins-like English.

- **norwegian.1** (`med.fe`): Wimmer 1887 pp. 276-279; new literal Wurda translation.
- **norwegian.2** (`med.ur`): old app closely mirrors Dickins wording; rewritten independently, and `meanings/younger-futhark.yaml` marks `yf-lb.ur` disputed.
- **norwegian.3** (`med.thurs`): Wimmer 1887 pp. 276-279; new literal Wurda translation.
- **norwegian.4** (`med.os`): old app rune `['ᚨ']` vs Wimmer `ᚮ` (`med.os`); `óss` means `river mouth` here (vs `god` in Icelandic stanza 4); see Wimmer 1887 p. 276 and note on Senra Silva 2010 p. 111.
- **norwegian.5** (`med.reid`): Wimmer 1887 pp. 276-279; new literal Wurda translation.
- **norwegian.6** (`med.kaun`): old app rune `['ᚲ']` vs Wimmer `ᚴ` (`med.kaun`).
- **norwegian.7** (`med.hagall`): old app rune `['ᚺ']` vs Wimmer `ᚼ` (`med.hagall`).
- **norwegian.8** (`med.naudr`): old app rune `['ᚾ']` vs Wimmer `ᚿ` (`med.naudr`).
- **norwegian.9** (`med.iss`): Wimmer 1887 pp. 276-279; new literal Wurda translation.
- **norwegian.10** (`med.ar`): old app rune `['ᛃ']` vs Wimmer `ᛆ` (`med.ar`).
- **norwegian.11** (`med.sol`): old app rune `['ᛊ']` vs Wimmer `ᛌ` (`med.sol`).
- **norwegian.12** (`med.tyr`): Wimmer 1887 pp. 276-279; new literal Wurda translation.
- **norwegian.13** (`med.bjork`): Wimmer 1887 pp. 276-279; new literal Wurda translation.
- **norwegian.14** (`med.madr`): old app rune `['ᛗ']` vs Wimmer `ᛘ` (`med.madr`).
- **norwegian.15** (`med.logr`): clause ordered literally as 'and ornaments are made of gold'.
- **norwegian.16** (`med.yr`): old app rune `['ᛉ']` vs Wimmer `ᛦ` (`med.yr`); old app drops initial 'Y' ('ew...') and uses `ᛉ`; fixed to 'Yew' and `ᛦ`.

## Icelandic Rune Poem (16 stanzas, 31 notes)

Settled from Wimmer 1887 pp. 281-288 (leaves `n308`-`n315`), preserving both the 16 inline Latin + king-heiti notes (AM 687 d 4to p. 2) and the 15 Latin-to-Icelandic word chains (p. 3, omitting `maðr`).

- **icelandic.1** (`med.fe`): Wimmer 1887 pp. 281-286; new literal Wurda translation; 3 kennings/descriptions extracted to `kennings/icelandic.yaml`.
- **icelandic.2** (`med.ur`): Wimmer 1887 pp. 281-286; new literal Wurda translation; 3 kennings/descriptions extracted to `kennings/icelandic.yaml`.
- **icelandic.3** (`med.thurs`): Wimmer 1887 pp. 281-286; new literal Wurda translation; 3 kennings/descriptions extracted to `kennings/icelandic.yaml`.
- **icelandic.4** (`med.os`): old app rune `['ᚨ']` vs Wimmer `ᚮ` (`med.os`).
- **icelandic.5** (`med.reid`): Wimmer 1887 pp. 281-286; new literal Wurda translation; 3 kennings/descriptions extracted to `kennings/icelandic.yaml`.
- **icelandic.6** (`med.kaun`): old app rune `['ᚲ']` vs Wimmer `ᚴ` (`med.kaun`).
- **icelandic.7** (`med.hagall`): old app rune `['ᚺ']` vs Wimmer `ᚼ` (`med.hagall`).
- **icelandic.8** (`med.naudr`): old app rune `['ᚾ']` vs Wimmer `ᚿ` (`med.naudr`).
- **icelandic.9** (`med.iss`): Wimmer 1887 pp. 281-286; new literal Wurda translation; 3 kennings/descriptions extracted to `kennings/icelandic.yaml`.
- **icelandic.10** (`med.ar`): old app rune `['ᛃ']` vs Wimmer `ᛆ` (`med.ar`); old app omits the second `ok` before `algróinn akr`; Wimmer 1887 p. 284 prints both conjunctions.
- **icelandic.11** (`med.sol`): old app rune `['ᛊ']` vs Wimmer `ᛌ` (`med.sol`).
- **icelandic.12** (`med.tyr`): Wimmer 1887 pp. 281-286; new literal Wurda translation; 3 kennings/descriptions extracted to `kennings/icelandic.yaml`.
- **icelandic.13** (`med.bjork`): old app note 2 mistranslates `viðr` ('tree, wood') as 'an escape' (Russian pivot error); corrected to tree/wood.
- **icelandic.14** (`med.madr`): old app rune `['ᛗ']` vs Wimmer `ᛘ` (`med.madr`).
- **icelandic.15** (`med.logr`): Wimmer 1887 pp. 281-286; new literal Wurda translation; 3 kennings/descriptions extracted to `kennings/icelandic.yaml`.
- **icelandic.16** (`med.yr`): old app rune `['ᛉ']` vs Wimmer `ᛨ` (`med.yr`); `fárbauti` translated literally as 'arrow's striker (giant)'.

## Swedish Rune Poem (19 stanzas, 19 notes)

Settled from Schnippel 1883 pp. 26 and 124 (MDZ `bsb00028567`, reproducing Stiernhielm 1685 *Anticluverius*) and Molhuysen 1908 pp. 33-37 (Granius's 12 Feb. 1600 letter; diacritic GIFs `fi50`-`fi64` verified visually and by MD5). The Nordic Animism English translation is stored exclusively in `third-party/swedish-en-nordic-animism.yaml` and is credited there.

- **swedish.1** (`med.fe`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.2** (`med.ur`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.3** (`med.thurs`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.4** (`med.os`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.5** (`med.reid`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.6** (`med.kaun`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.7** (`med.hagall`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.8** (`med.naudr`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.9** (`med.iss`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.10** (`med.ar`): old app uses Elder Futhark `['ᛃ']` instead of `ᛆ` (`med.ar`).
- **swedish.11** (`med.sol`): old app uses Elder Futhark `['ᛊ']` instead of `ᛌ` (`med.sol`); old app duplicated stanza 10's English line verbatim; fixed in `third-party/swedish-en-nordic-animism.yaml` from 2023-06-02 snapshot.
- **swedish.12** (`med.tyr`): old app dropped the opening word before `i Vatŭm ledast`; restored from Molhuysen 1908 p. 36 and Schnippel 1883 p. 124 no. 12.
- **swedish.13** (`med.bjork`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.14** (`med.logr`): Schnippel 1883 p. 124 and Molhuysen 1908 p. 36 where attested.
- **swedish.15** (`med.madr`): old app uses Elder Futhark `['ᛗ']` instead of `ᛘ` (`med.madr`).
- **swedish.16** (`med.yr`): old app uses Elder Futhark `['ᛉ']` instead of `ᛦ` (`med.yr`); Schnippel 1883 p. 124 reads `Ormager Tingzägor` (variant of `Aur madur Þing söker`).
- **swedish.17** (`unmapped (null)`): calendar golden-number sign absent from `wurda-alphabet`; kept with `letter_id: null` and `unmapped_reason`.
- **swedish.18** (`unmapped (null)`): calendar golden-number sign absent from `wurda-alphabet`; kept with `letter_id: null` and `unmapped_reason`.
- **swedish.19** (`unmapped (null)`): calendar golden-number sign absent from `wurda-alphabet`; kept with `letter_id: null` and `unmapped_reason`.

## Abecedarium Nordmannicum (11 verse lines)

Not present in the old app. Added from Muellenhoff & Scherer (1873), section V, p. 12 and commentary pp. 283-285, cross-checked against Wimmer (1887), pp. 235-237. All 16 Younger Futhark runes map to `yf-lb.*` in manuscript order (`man` before `lagu`).

## Elder Futhark Meanings (24 entries)

Comparison against `Runatal/Assets/ElderFuthark.json`:

- **`elder.fehu`** (reconstructed): old app `cattle, property, wealth`; curated `livestock, cattle, wealth`.
- **`elder.uruz`** (disputed): old app `aurochs, ox`; curated `aurochs; or drizzle, rain, water (disputed)`. **Updated**: old app omits the rain/drizzle (`*ūrą`) competing proposal.
- **`elder.thurisaz`** (disputed): old app `thurs, giant, thorn, jotun, troll`; curated `giant, monster; thorn in later English (disputed)`. **Updated**: old app mixes 'giant' and OE 'thorn' without marking the divergence.
- **`elder.ansuz`** (reconstructed): old app `Æsir, gods`; curated `god, deity (a member of the Aesir)`.
- **`elder.raido`** (reconstructed): old app `riding, travel, way`; curated `ride, journey`.
- **`elder.kaunan`** (disputed): old app `boil, sickness, carbuncle, torch`; curated `ulcer, boil, sore; or torch (disputed)`. **Updated**: old app merges Nordic 'boil' and OE 'torch' without marking the dispute.
- **`elder.gebo`** (reconstructed): old app `gift`; curated `gift`.
- **`elder.wunjo`** (reconstructed): old app `joy, bliss, delight`; curated `joy, delight`.
- **`elder.hagalaz`** (reconstructed): old app `hail`; curated `hail (precipitation)`.
- **`elder.naudiz`** (reconstructed): old app `need, distress`; curated `need, distress, compulsion`.
- **`elder.isaz`** (reconstructed): old app `ice`; curated `ice`.
- **`elder.jera`** (reconstructed): old app `year, good year`; curated `year, harvest season`.
- **`elder.eihwaz`** (disputed): old app `tree, yew`; curated `yew tree; reconstructed form and original vowel/consonant value disputed`.
- **`elder.pertho`** (disputed): old app `stone, rock, hide`; curated `unknown / disputed`. **Major correction**: old app's 'stone, rock, hide' is unsourced and excluded.
- **`elder.algiz`** (disputed): old app `protect, elk`; curated `elk (*algiR / *elhaz); or elk-sedge (disputed)`. **Major correction**: old app's 'protect' has no primary-witness basis.
- **`elder.sowilo`** (reconstructed): old app `sun`; curated `sun`.
- **`elder.tiwaz`** (reconstructed): old app `Tyr`; curated `god, deity (the god Tiw / Tyr)`.
- **`elder.berkanan`** (reconstructed): old app `Birch, twigs of birch`; curated `birch, birch twig`.
- **`elder.ehwaz`** (reconstructed): old app `horse`; curated `horse`.
- **`elder.mannaz`** (reconstructed): old app `man`; curated `human being, person, man`.
- **`elder.laguz`** (reconstructed): old app `water`; curated `water, lake, liquid`.
- **`elder.ingwaz`** (reconstructed): old app `Freyr`; curated `Ing (legendary hero or fertility deity)`. **Updated**: old app replaces Ing with Norse Freyr.
- **`elder.othala`** (reconstructed): old app `day`; curated `ancestral land, homeland, inheritance`.
- **`elder.dagaz`** (reconstructed): old app `allodium, land-holding, inheritance`; curated `day`.
