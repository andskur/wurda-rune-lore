# Poem Kennings and Descriptions: Selection Decisions

This report documents every stanza without a phrase, every dropped candidate, and every excluded variant across the five rune poems.

## Summary Counts

| File | Total | Kenning | Description | Doubtful |
| --- | --- | --- | --- | --- |
| `kennings/icelandic.yaml` | 48 | 29 | 19 | 1 |
| `kennings/icelandic-variants.yaml` | 18 | 12 | 6 | 2 |
| `kennings/n-a104.yaml` | 6 | 6 | 0 | 1 |
| `kennings/old-english.yaml` | 20 | 10 | 10 | 5 |
| `kennings/norwegian.yaml` | 10 | 5 | 5 | 1 |
| `kennings/swedish.yaml` | 5 | 3 | 2 | 1 |
| `kennings/abecedarium-nordmannicum.yaml` | 1 | 0 | 1 | 0 |
| **Total** | **108** | **65** | **43** | **11** |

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

Borderline notes and dropped candidates within included stanzas:

- **1 feoh**: `frōfur fīra gehwylcum` is kept as a `description` (doubtful) because *fīra* depends on dative *gehwylcum*, not on *frōfur*.
- **2 ūr**: `fela frēcne dēor` ("very fierce beast") and `mōdig wuht` ("bold creature", inside `þæt is mōdig wuht`) are dropped in favour of the compact epithet `mǣre mōrstapa`, because they are either part of a wider narrative clause (`fela frēcne dēor feohteþ mid hornum`) or a separate demonstrative clause (`þæt is...`).
- **4 ōs**: `ēadnys and tōhiht` ("happiness and hope") is dropped because it closes the dative clause `and eorla gehwām ēadnys and tōhiht` rather than naming the rune directly like the three opening subject complements.
- **7 gyfu**: `gumena ... gleng` is taken with `...` marking omitted *byþ*. Coordinated continuations (`herenys`, `wraþu`, `wyrþscype`, and `ār and ætwist`) depend on the same clause rather than forming tight standalone noun phrases.
- **13 ēoh**: `ūtan unsmēþe trēow` is a fuller clause description ("tree rough on the outside") left out in favour of the compact `hyrde fȳres` and `wyn on ēþle`.
- **19 eh**: `hors hōfum wlanc` ("horse proud of its hooves") starts the relative/locative scene `ðǣr him hæleþe ymb...`, and `ǣfre frōfur` ("ever a comfort") sits inside the coordinated predicate clause `and byþ unstyllum ǣfre frōfur`; both are dropped in favour of `æþelinga wyn`.
- **24 dæg**: `myrgþ and tōhiht` ("mirth and hope") and `eallum brīce` ("useful to all") belong to the trailing dative predicate (`ēadgum and earmum, eallum brīce`) rather than compact appositive phrases like `Drihtnes sond` and `mǣre Metodes lēoht`.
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

Dropped second half-lines inside included Norwegian stanzas (all are separate statements or gnomes about something else, not phrases naming the rune's thing):

- **4 óss**: *en skalpr er sværða* ("and [is] a scabbard of swords", separate clause about a scabbard/sheath).
- **6 kaun**: *bǫl gørver mann fǫlvan* ("bale makes a man pale").
- **7 hagall**: *Kristr skóp hæimenn forna* ("Christ shaped the ancient world").
- **9 íss**: *blindan þarf at læiða* ("a blind man needs to be led").
- **10 ár**: *get ek at ǫrr var Fróðe* ("I think Fróði was generous").
- **11 sól**: *lúti ek helgum dóme* ("I bow to the holy decree").
- **12 týr**: *opt værðr smiðr at blása* ("often the smith must blow").
- **13 bjarkan**: *Loki bar flærðar tíma* ("Loki bore the luck of deceit").
- **14 maðr**: *mikil er græip á hauki* ("great is the talon on the hawk").
- **16 ýr**: *vant er, er brennr, at svíða* ("it is wont to singe when it burns").

## Swedish Rune Poem (`kennings/swedish.yaml`)

5 clear nominal phrases taken: `frände ro` (Granius 1600, `med.fe`), `qwinne-qwaal` (`med.thurs`, omitting leading rune name `Thors` / `Tors`), `enda kost` (`med.naudr`, omitting leading rune name `Nöd`), `bro bredast` (`med.iss`, omitting leading rune name `Is-` / `īs`), and `Landsens ära` (Granius 1600, `med.logr`). English glosses are independent literal translations from Early Modern Swedish, not copied or derived from third-party translations.

Dropped parts within included Swedish stanzas:

- **1 fé (Schnippel reading)**: `Fugle frände roo` is corrupt or obscure in the first word; Granius's `frande ro` is taken instead with `reading_uncertain: true`. The calendar prognosticon `Frid all roo id est Frucht Ahr` is excluded.
- **3 þurs**: leading `Thors` (Granius `Tors`) is the rune name (*þurs*), not the god Thor, so only `Qwinne-Qwaal` is taken. Prognosticon `id est Swar Qwinnefödsell.` is excluded.
- **8 nauð**: leading `Nöd` (Granius `Nödh är`) is the rune name, so only `enda kost` is taken. Prognosticon `nordanwäder kallast id est dyr Tijdh.` is excluded.
- **9 íss**: leading `Is-` (Granius `īs`) is the rune name, so only `bro bredast` is taken (matching Norwegian *Ís kǫllum brú breiða*). Prognosticon `id est Isköld / Winterahr.` is excluded.
- **14 lǫgr (Schnippel reading)**: `Lag / Landzrätt` gives single-word synonyms for law rather than a poetic phrase; Granius's `Landsens ära` is taken.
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

Excluded variant readings from `poems/icelandic.yaml` (complete list):

- **Stanza 3 (`icelandic.3`)**: `íbúi` ("inhabitant", AM 461 12mo) for `búi` (illegible in AM 687): minor lexical/prefix substitution for a single word already covered by `kletta búi`.
- **Stanza 10 (`icelandic.10`)**: `ok vel flest þat er vill` (AM 461 12mo) for `algróinn akr`: clause naming nothing.
- **Stanza 13 (`icelandic.13`)**: `vegsamligr` ("splendid, glorious", Bugge) for `ungsamligr`: modern editorial conjecture, not a manuscript reading.
- **Stanza 16 (`icelandic.16`)**: stanza 16 omitted entirely (AM 461 12mo): absence of stanza, not a phrase.
- **Stanza 16 (`icelandic.16`)**: `óbrotgjarnt` (Kalund's reading of AM 687 d 4to) vs Wimmer's reading of the mark before `brotgjarnt` as `ok`: disputed reading of a single prefix/abbreviation, not a separate manuscript phrase.
