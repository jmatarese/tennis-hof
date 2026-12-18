# Data register: every quality problem and augmentation task

One row per thing we have found wrong, odd or missing in the data, and per
thing we plan to add. **Nothing found goes unrecorded**: add a row the moment
you notice it, even before anyone decides what to do (Brief §8: provenance and
a quality flag per variable; §11: transparent missing-data treatment).

- A row is never deleted. When it's handled, set **Status** and link the
  decision (`docs/decisions/`) or PR.
- Counts are from snapshot `v1` unless noted. Counting rows (how many, where)
  is fine during the blind phase; never split them by Hall status (0002).
- **Gap type** (principle P4, [`principles.md`](principles.md)): for anything
  missing, say whether it is `history` (never existed), `source` (exists, but
  not in Sackmann: an augmentation task) or `quality` (in the data but
  unreliable). Put it in the Problem cell; `?` until the audit settles it.
- Status: `open` (not decided) · `decided` (rule agreed, not built) ·
  `done` (built and checked) · `wontfix` (decided to leave, with reason).

Descriptive analyses worth reporting (not data problems) are listed in
[`analyses.md`](analyses.md).

## Quality problems in the source data

| ID | Problem | Size (ATP / WTA) | Found | Status | Decided in |
|---|---|---|---|---|---|
| Q1 | Self-matches: winner id = loser id. ATP: 3 "Unknown" vs "Unknown"; WTA: 1 where one of the two ids is wrong. Gap type: `source` | 3 / 1 | repo setup | decided: the 3 ATP rows count for no player; the WTA row's correct id is looked up (A9) | 0006 |
| Q2 | A player recorded as "Unknown". Checked 2026-11-30: all ATP 1968–80, real matches against an unidentified opponent (loser unknown in 78 of 90). Gap type: `source` (historical draws name them) | 90 / 0 | repo setup | decided: the known player's result and advancement count; opponent-based measures treat the opponent as missing (no assumed strength); identify opponents (A9) | 0006 |
| Q3 | "Bye" rows: no match was played | 2 / 0 | repo setup | decided: dropped from the analysis (no round won; byes follow seeding, i.e. ranking, so crediting them double-counts). Sackmann omits nearly all other byes anyway | 0006 |
| Q4 | Rows sharing tourney_id + match_num but not identical. Checked 2026-11-30: all are distinct real matches in different rounds (match numbering restarts per round in 5 WTA events, e.g. US Open 1973 R128 and R64). Not a data error; the flag's key is too narrow (tourney_id + round + match_num is unique: 0 rows, checked 2026-12-18) | 0 / 32 | repo setup | decided: rows kept; flag key fixed in #18 | 0006 |
| Q5 | Impossible values: negative stats or ages, text in number columns (`"exho"` as draw size). Checked 2026-11-30: negative ages 23 (wrong birth dates in the players file, e.g. one player accounts for 6 rows), negative `l_bpSaved` 2 (ATP Tokyo 1991), text draw size 5. Results (who won) are not affected. Gap type: `quality` | 2 / 24 | repo setup | decided: set to missing now (raw value kept); corrected later from a source (A10) | 0006 |
| Q6 | A player with two different ranks in the same week. Checked 2026-11-30 (non-holdout): 760 player-weeks, 88% in 2019–2026; median gap between the two ranks 349 places; none involves a top-10 rank; no stress-test player affected. Gap type: `quality` | 1,198 / 452 ranking rows | repo setup | decided: rank set to missing for that player-week (not the better, worse or neighbouring rank); check against official archives (A11) | 0006 |
| Q7 | Exact duplicate ranking rows | 181 / 55 | repo setup | done: dropped in `data.load` (no information lost) | data/README |
| Q8 | Surface `clay` in lower case | 0 / 31 (2025) | repo setup | done: normalised to `Clay` | data/README |
| Q9 | Missing surface. Checked 2026-12-18: always a whole event (1,002 events, none partly missing); ATP 10.2% of 1960s and 5.5% of 1970s matches, ~0 after 1985 (53 rows in the 2020s); WTA 7–8% in the 1970s–80s; mostly level `A` (ATP), `W` (WTA) and team events `D` (incl. BJK Cup qualifiers 2024–26). Many are small UK and US events (Glasgow, Norwich, Hampstead, Frinton, WCT stops), so missingness may be linked to the surface itself. 231 events have a single surface under the same name in other years (not proof: venues changed surfaces). Stress tests: Gerulaitis 32, Evert 21, Gottfried 19, Austin 14, Navratilova 12 matches; Muster 0. Gap type: `source` | 2,990 / 4,897 matches | repo setup | decided: look up first (A12); fallback available-case (counts everywhere except surface measures) | 0007 |
| Q10 | Missing birth date. Checked 2026-12-18 (non-holdout): most missing dates belong to players with no tour-level match. With 1+ match: 1,701 / 2,144 missing; 50+ matches: 6 / 12 (all first played in 1968–79); 200+ matches or ever top 10: 0; ever top 100: 2 / 0. 87 ATP players have year only (month `00`), none with a tour-level match. All 16 stress tests have full dates. Gap type: `source` | 14,964 / 35,176 players (non-holdout) | repo setup | decided: no measure uses age; kept as metadata | 0007 |
| Q11 | Missing ranking points. Checked 2026-12-18: ATP none at all 1973–89, ~10–14% of rows 1990–98 (incl. ~70 top-10 rows a year), ~0 after; WTA none 1984–85, 96% of 1986, 7% of 1987, ~0 after. Match-level `rank_points` missing likewise (ATP 46k matches 1970s–80s). Official points did exist before 1990 (ATP used an average-points system), so gap type: `source` | ATP 1973–89, WTA 1984–86 | repo setup | decided: look up first (A14); points used only normalised within week (method in #10) | 0007 |
| Q12 | Weekly rankings start 1973-08-27 (ATP) and 1984-01-02 (WTA; real WTA rankings began 1975). Checked 2026-12-18: ATP has only 7, 10, 7 and 2 lists in 1973–76, then 32–45 a year, weekly from 1990; WTA weekly from 1984. Stress tests: matches before their tour's first list in our data: Austin 93% (33 titles, 2 majors), Evert 71% (130 titles, 15 majors), Navratilova 56% (95 titles, 8 majors), Gottfried 9%, Gerulaitis 3%. Gap type: ATP before Aug 1973 `history`; ATP weeks between early lists `?`; WTA 1975–83 `source` | — | repo setup | open | #5 |
| Q13 | Pre-Open careers absent (e.g. Court shows 11 majors, not 24; Connolly has no matches). Gap type: `source` (results exist in historical records) | — | repo setup | open | #5, #9 |
| Q14 | Malformed scores: `UNK` 256; `&nbsp;` 18 (web-scrape residue); `NA` 6; sets run together (`6-4-6-2`, `6-36-3`); spreadsheet dates (`3-Oct` = 10-3) 9 WTA; partial or uncertain (`6-4 ?-?`, trailing `?`); `Played and unfinished` | 204 / 316 non-standard strings | 2026-11-29 (#1 work) | decided: repair only where exactly one reading exists (raw kept, every repair logged), else score missing; unknown endings count as results, flagged `ending unknown`, with a sensitivity check without them; look up endings (A3) | 0006 |
| Q15 | Missing score | 3 / 1 | 2026-11-29 | decided: as unknown endings in Q14 | 0006 |
| Q16 | `tourney_level` codes applied after the fact and inconsistently: ATP `M` back to 1968 (Masters 1000 began 1990); year-end Masters `M` 1970–89 then `F`; WTA year-end championships `F` only 1975, 2000–14, 2016+ (else `W`); WTA tiers `T2`–`T4` only 2000–08; ATP Olympics `A` 1984–2021, `O` 2024; Next Gen Finals (U21) coded `F`; Grand Slam Cup and WCT Finals coded `A` | — | 2026-11-29 | decided: codes kept as provenance only; event value measured | 0004 |
| Q17 | 2023 ATP Tour Finals: some matches coded `A`, the rest `F` | 9 rows seen (non-holdout) | 2026-11-29 | open | 0004 (event table) |
| Q18 | Non-tour rows in the WTA files: `CC` ITF circuits 1996–2003, `E` exhibitions 1970–87, `J` juniors, `35+H`/`50+H` seniors 2025, consolation plates (Wimbledon Plate 1968–89 etc.) | — / 1,223 + 234 + 4 + 145 + ~577 (non-holdout) | 2026-11-29 | decided: juniors, seniors, ITF circuits, plates kept, flagged, weight 0; exhibitions classified per event in A1 (top-level event with a weak field → normal weighting) | 0004 |
| Q19 | Team events hidden inside level `A`: World Team Cup (Düsseldorf), Nations Cup, ATP Cup, United Cup, Laver Cup | ~1,000 rows | 2026-11-29 | decided: `event_type` = team event | 0004 |
| Q20 | Non-standard scoring formats, 1968–79: pro sets (`10-7`), VASSS 31-point (`31-24`), one-set matches (`best_of = 1`) | 16 / 75 (non-holdout; 138 WTA in all) | 2026-11-29 | decided: kept, `format` recorded | 0004 |
| Q21 | Dead rubbers can't be identified: team-event files hold singles rubbers only, so the tie score before rubbers 4–5 is unknown | all `D` ties | 2026-11-29 | decided: weight 0 once identified; needs A2 | 0004 |
| Q22 | Codes not in Sackmann's data dictionary: level `O`, rounds `BR` (bronze/third place, 1968–74 events and Olympics), `ER` (2007 ATP round-robin experiment events) | — | repo setup / 2026-11-29 | open: meaning to confirm in audit | 0004 |
| Q23 | Davis Cup format changes: all rubbers best-of-3 since 2019; World Group / zone structure changes | — | 2026-11-29 | open | 0004 |
| Q24 | Inductee list is preliminary: 7 alias matches unchecked; Pancho Segura has two ids (100002, 202515); no profile URLs for the 2023–26 classes; doubles specialists in the list | 94 matched, 121 unmatched | repo setup | open | #9 |
| Q25 | `DEF` means different things by era: ATP 1970s–80s mostly no games played (106 of 129, likely no-shows, i.e. walkovers), 1990s+ mid-match (disqualifications, e.g. McEnroe AO 1990); WTA 2010s mostly no games (21 of 22). Gap type: `quality` (conduct vs no-show not recorded) | 161 / 28 | 2026-11-29 (#2 work) | decided: mid-match defaults count as losses; no-game defaults follow the walkover rule | 0005 |
| Q26 | Walkover and retirement rates change by era. Retirements per 1,000 matches: ATP 9.8 (1968–72) → 31.4 (2010s), WTA 6.8 → 28.8. Walkovers: ATP 25.0 → 2.5 (1980s) → 6.7 (2020s). Gap type: `?` (real change in the game and rules, or incomplete early recording) | 4,012 RET, 1,307 W/O / 2,948 RET, 1,265 W/O | 2026-11-29 | open: audit compares a sample of early draws with official records | 0005 |
| Q27 | `Played and unfinished` / `ABD`: match not completed, winner recorded | 31 / 7 | 2026-11-29 | decided: no performance result; advancement counts | 0005 |
| Q28 | Surface categories are not comparable over time: carpet goes from ~16% of matches (1970s–90s) to 0 (2010s); indoor/outdoor is not recorded; court speed within a surface changed. Gap type: `quality` (a category, not a measurement) | — | 2026-12-18 (#4 work) | open | #4 |
| Q29 | Ranking points change scale: the ATP No. 1's median points jump from ~6,600 (2008) to ~11,000 (2009, new system); WTA No. 1 had ~300 points in 1990–95 (average-based system) and ~6,000 in 2000. Raw points can't be compared across eras | — | 2026-12-18 (#4 work) | decided: points normalised within week (method in #10) | 0007 |
| Q30 | Early ATP rankings are sparse: 600–4,400 rows a year in 1973–83 against 20,000+ from 1984 (not every week, and fewer ranks per list) | — | 2026-12-18 (#4 work) | open | #5 |
| Q31 | Draw completeness is lower before 1976 (ATP): matches recorded ≥ 95% of draw−1 in 63% of 1967–71 events, 76% 1972–75, 91% 1976–80, 98% 1986–90. Byes explain part (e.g. AO 1969–71: 47 matches = a 48-player draw coded 64); some majors look short (US Open 1970 men: 107 of 127). Gap type: `?` (audit separates byes from missing matches) | 424 ATP events 1967–71 | 2026-12-18 (#5 work) | open | #5 |
| Q32 | `draw_size` contradicts the recorded matches at some majors: RG 1972 men (64, 79 matches), AO 1974 men (32, 63), RG 1970 women (32, 63), US Open 1972–73 women (64, 79 and 71). Gap type: `quality` | — | 2026-12-18 (#5 work) | open | #5 |
| Q33 | WTA `draw_size` missing for most events before 1986 (known for 192 of 848 events in 1967–71). Gap type: `source` | — | 2026-12-18 (#5 work) | open | #5 |
| Q34 | Rank at match time (`winner_rank`, `loser_rank`) is missing wherever lists are: ATP 0% known before Aug 1973, 9% in 1976 (2 lists); WTA 0% before 1984. Measures like wins over top-10 players can't be built from Sackmann ranks for those years. Gap type: as Q12 | — | 2026-12-18 (#5 work) | open | #5 |
| Q35 | No retirement or "last significant season" date in the data; any career end must be derived. Checked 2026-12-18 (non-holdout, 200+ tour-level matches, last match by 2020: 682 players): 132 (19%) played 3+ years after their last top-100 year, 50 (7%) 5+ years. Stress tests: Muster last top-100 year 1999, last match 2011; Navratilova 1994 vs 2005; Austin last 20-match season 1983, last match 1994; del Potro 2019 vs 2022. Gap type: `source` (announced retirements exist; "significant factor" is undefined by the ITHF) | — | 2026-12-18 (#6 work) | open | #6 |

## Augmentation tasks (data to add)

| ID | What to add | Why | Source (candidates) | Status | Decided in |
|---|---|---|---|---|---|
| A1 | Event table: event × year → our `event_type`, official historical category, draw size, field strength | Replace Sackmann codes with documented categories and measured event value (Q16, Q17, Q19) | Tournament records, ATP/WTA archives; field strength computed from our data | decided | 0004 |
| A2 | Davis Cup / BJK Cup tie results, including doubles rubbers | Identify dead rubbers (Q21) | daviscup.com, billiejeankingcup.com archives | decided | 0004 |
| A3 | Corrected scores and match endings, each with a source | Fix Q14/Q15 where a reliable source exists (above all: which `UNK` matches were really walkovers or retirements); otherwise keep missing | Tournament archives, ATP/WTA match pages | decided | 0006 |
| A4 | WTA weekly rankings 1975–83 | Ranking dimension for 1970s–early-80s careers (Q12) | to find | open | #5 |
| A5 | Coverage for 1968–71 and ATP careers before rankings (1968–Aug 1973) | Brief §2 data-availability breakpoint (Q12, Q13) | to find; data audit decides | open | #5 |
| A6 | Inductee master-set fields: tour/gender, category, profile URL | Validation metadata (Q24) | tennisfame.com | open | #9 |
| A7 | Pre-Open careers for the separate historical validation (e.g. Connolly) | Brief §9 | to find | open | #9 |
| A8 | Official historical tiers as metadata (Grand Prix tiers, WTA Tier I–V incl. the 1990s) | Context for A1; never a silent mapping | ATP/WTA archives | decided | 0004 |
| A9 | Names and ids of unknown opponents (Q2) and the wrong id in the WTA self-match (Q1) | Opponent strength for those matches; keeps the record complete | Historical draws (tournament programmes, ITF/ATP archives, newspapers) | decided | 0006 |
| A10 | Corrected values for Q5 (birth dates behind the negative ages, break-point stats, draw sizes) | Replace missing with sourced values | ATP/WTA player profiles, tournament records | decided | 0006 |
| A11 | Official rank for the player-weeks with two ranks (Q6) | Replace missing with the official value | ATP/WTA ranking archives | decided | 0006 |
| A12 | Surface (and indoor/outdoor) for the 1,002 events missing it | Surface measures for 1968–85 careers (Q9, Q28) | Tournament records, newspapers, ITF/ATP/WTA archives | decided | 0007 |
| A13 | Birth dates for players missing them, starting with those with the most matches | Any age-based measure (Q10) | ATP/WTA/ITF profiles, Wikidata (`wikidata_id` column) | decided: low priority (no measure uses age) | 0007 |
| A14 | Official ranking points before 1990 (ATP) and 1987 (WTA) | Points-based measures in the early rankings era (Q11) | ATP/WTA ranking archives | decided | 0007 |
| A15 | Draw sheets for 1968–75 events (complete draws, byes, correct draw sizes) | Separate missing matches from byes; fix draw sizes (Q31–Q33) | Tournament programmes, ITF/ATP/WTA archives, newspapers | open | #5 |
| A16 | Contemporary year-end rankings for 1968–72 (published lists by tennis writers and magazines) | Only ranking-like record before computer rankings. Expert judgment, not results: kept as a separate, labelled variable if used | Historical publications | open | #5 |
| A17 | Announced retirement (and comeback) dates per player, with source | A documented career end to compare with data-derived proxies (Q35) | ATP/WTA/ITF news, player profiles, Wikidata | open | #6 |
