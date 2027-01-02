# Poem Kennings and Descriptions: Selection Decisions

This report documents every stanza without a phrase, every dropped candidate, and every excluded variant across the five rune poems.

## Summary Counts

| File | Total | Kenning | Description | Doubtful |
| --- | --- | --- | --- | --- |
| `kennings/icelandic.yaml` | 48 | 29 | 19 | 1 |
| `kennings/icelandic-variants.yaml` | 18 | 12 | 6 | 2 |
| `kennings/n-a104.yaml` | 6 | 6 | 0 | 1 |
| `kennings/old-english.yaml` | 20 | 11 | 9 | 5 |
| `kennings/norwegian.yaml` | 10 | 5 | 5 | 1 |
| `kennings/swedish.yaml` | 5 | 3 | 2 | 2 |
| `kennings/abecedarium-nordmannicum.yaml` | 1 | 0 | 1 | 0 |
| **Total** | **108** | **66** | **42** | **12** |

## Selection Rule

A phrase is taken only if it stands for the rune's own thing as subject complement or apposition (for example *hyrde fȳres* for *ēoh*). Excluded: whole statements, second half-lines about something else, and kennings for another thing mentioned in the stanza.

Duplicate phrases across poems (*gumna góði* and *moldar auki* in both Norwegian and Icelandic) are kept as separate records in data and joined on screen.

## Old English Rune Poem (`kennings/old-english.yaml`)

20 phrases taken from 15 stanzas (14 mapped to `fu.*` plus `ior` with `letter_id: null`).

Stanzas with no phrase taken:

- **3 þorn**: whole statement about sharpness and harm (*byþ ðearle scearp...*).
- **5 rād**: adjectival predicate and clause (*on recyde rinca gehwylcum sēfte and swīþhwæt...*).
- **6 cēn**: adjectival predicates and clause (*cwicera gehwām cūþ on fȳre, blāc and beorhtlīc...*).
- **8 wynn**: full clause (*ne brūceþ ðe can wēana lȳt...*).
- **10 nȳd**: adjectival predicate and clause (*nearu on brēostan...*).
- **15 eolhxsecg**: habitat and wounding statements.
- **16 sigel**: clause (*sēmannum symble biþ on hihte...*); *fisces beþ* names the sea and *brimhengest* names the ship, not the sun.
- **18 beorc**: adjectives and clauses (*blēda lēas...*).
- **20 mann**: adjective and clauses (*on myrgþe his māgan lēof...*).
- **21 lagu**: clause (*lēodum langsum geþūht...*); *brimhengest* names the ship, not the sea.
- **22 ing**: narrative statements.
- **23 ēþel**: adjective and conditional clause (*oferlēof ǣghwylcum men...*).
- **26 æsc**: adjectives and clauses (*oferhēah, eldum dȳre...*).
- **29 ēar**: adjective and temporal clause (*egle eorla gehwylcun...*).

Borderline notes within included stanzas:

- **7 gyfu**: `gumena ... gleng` is taken with `...` marking omitted *byþ*. Coordinated continuations (`herenys`, `wraþu`, `wyrþscype`, and `ār and ætwist`) depend on the same clause rather than forming tight standalone noun phrases.
- **13 ēoh**: `ūtan unsmēþe trēow` is a fuller clause description ("tree rough on the outside") left out in favour of the compact `hyrde fȳres` and `wyn on ēþle`.
- **25 āc**: *ganotes bæþ* names the sea, not the oak, and is excluded.
- **28 īor**: `ēafixa` is kept with `letter_id: null` because `wurda-alphabet` maps `ᛡ` to `fu.ger` and has no separate `fu.ior` id.

## Norwegian Rune Poem (`kennings/norwegian.yaml`)

10 phrases taken.

Stanzas with no phrase taken:

- **1 fé**: whole statements (*vældr frænda rógi; føðisk ulfr í skógi*).
- **2 úr**: prepositional statement and wolf/reindeer line (*er af illu járni; opt løypr hreinn á hjarni*).
- **3 þurs**: whole statements (*vældr kvenna kvillu; kátr verðr fár af illu*).
- **5 reið**: whole statements (*kveða hrossum vesta; Reginn sló sverðit bezta*).
- **8 nauð**: whole statements (*gerir neppa kosti; nǫktan kelr í frosti*).
- **15 lǫgr**: relative clause (*er, er fellr ór fjalli foss*) and second clause about gold.

## Swedish Rune Poem (`kennings/swedish.yaml`)

5 clear nominal phrases taken: `frände ro` (Granius 1600, `med.fe`), `Thors Qwinne-Qwaal` (`med.thurs`), `enda kost` (`med.naudr`), `Isbro bredast` (`med.iss`), and `Landsens ära` (Granius 1600, `med.logr`). English glosses are independent literal translations from Early Modern Swedish, not copied or derived from third-party translations.

Stanzas left out:

- **1 fé (Schnippel reading)**: `Fugle frände roo` is corrupt or obscure in the first word; Granius's `frande ro` is taken instead with `reading_uncertain: true`.
- **2 úr**: `Vur i Wästanwäder` / `Ur väder värst` (weather statements/clauses, unclear nominal referent).
- **4 óss**: `Oos läger i Wedio` / `Ōs i hvario å` (locative phrases or obscure wording).
- **5 reið**: `Rytter i Hestesprung` / `Ridher hästespräng` (rider phrase/clause rather than a noun phrase naming riding).
- **6 kaun**: `Kön t kättie wärsta` / `kön i köte värst` (folk-etymological clause about lust).
- **7 hagall**: `Hardwall i boo bäste` / `Hagaller i bo bäst` (superlative locative clauses).
- **10 ár**: `Arleblad / Areblad` / `År i bladhe vidast` (obscure compound / locative clause).
- **11 sól**: `Solknäbog / Sool högst Himmel` / `Sōl i himbla högast` (obscure compound / locative clause).
- **12 týr**: `Tider Wintrom ledast` / `Tijr i vatum ledast` (corrupt/unclear name and locative clause).
- **13 bjarkan**: `Biörkbrumar frodast / Biörkeskog grönast` (short clauses with superlative adjectives).
- **14 lǫgr (Schnippel reading)**: `Lag / Landzrätt` gives single-word synonyms for law rather than a poetic phrase; Granius's `Landsens ära` is taken.
- **15 maðr**: `Mager Mullägor` (meaning unclear).
- **16 ýr**: `Ormager Tingzägor` / `Aur madur Þing söker` (meaning unclear in both witnesses).
- **17-19 (calendar signs)**: `Aflagt / olagit`, `Twe sämer best`, `Belgbunden Thor` (calendar prognostica without clear rune-thing phrases and unmapped in `wurda-alphabet`).

## Abecedarium Nordmannicum (`kennings/abecedarium-nordmannicum.yaml`)

Only line 10 (`thê leohto`, "the bright", `yf-lb.logr`, marked `reading_uncertain: true`) truly describes the rune's thing. Lines 1-9 and 11 only place the runes in order (`Feu forman`, `Ûr after`, `Thuris thritten stabu`, `Ôs ist himo oboro`, `Rât endôst ritan`, `Chaon thanne cliuôt`, `Hagal Naut habêt`, `Îs Âr endi Sôl`, `Tiu Brica endi Man midi`, `Ŷr al bihabêt`).

## Icelandic Rune Poem Variants (`kennings/icelandic-variants.yaml`)

18 variant readings added with `variant_of` linking each to its main phrase in `kennings/icelandic.yaml`.

Note on `icelandic.10.3.var.1` (`dala dreyri`, AM 687 d 4to): this variant means **rivers**, taking *ár* as the plural of *á* ("river") rather than *ár* ("harvest year").

Excluded variant readings from `poems/icelandic.yaml`:

- `vegsamligr` (stanza 13, `ungsa͡mligr`): modern editorial conjecture by Bugge.
- `ok vel flest þat er vill` (stanza 10, AM 461 12mo): clause naming nothing.
- `óbrotgjarnt` (stanza 16, Kalund's reading of AM 687 d 4to): reading/emendation dispute over a single prefix/abbreviation rather than a distinct manuscript phrase.
- Pure spelling variants (for example `íbúi` for `búi` in stanza 3) and omitted-stanza notes (AM 461 omitting stanza 16).
- Damaged-letter notes and illegible readings.
