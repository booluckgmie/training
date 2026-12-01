# Facilitator notes — SPE-UM Workshop (30 Dec 2026, 2–5 PM, DK3)

## Files
- `SPE-UM_Workshop_STUDENT.ipynb` — give to students (blanks `____`, 🐞 bug cells, trap-hunt checklist)
- `SPE-UM_Workshop_SOLUTION.ipynb` — yours; also project it for checkpoints
- `field_data.csv` — messy export (students upload this in Colab)
- `field_clean.csv` — rescue file for pairs stuck on cleaning

## Before the day
- Host all three data/notebook files on a GitHub repo or shared Drive; put ONE short link / QR on the first slide.
- Test the student notebook in a fresh Colab session (and a @siswa account). The notebook was tested here with pandas 3.0; Colab ships pandas 2.x, so run it once on Colab.
- Ask organisers for 1–2 student helpers.

## Answer key — the 5 traps
1. Well names inconsistent (`w-01`, `W01`, ` W-01 `) -> strip/upper/regex
2. Dates stored as text in 2 formats -> `pd.to_datetime(format="mixed")`
3. Negative oil rates (-999) -> set to NaN
4. W-04 reported in Sm3 -> x 6.2898 to bbl
5. 45 duplicated rows -> `drop_duplicates(subset=["DATEPRD","WELL"])`
Expected after cleaning: 6,576 rows (6 wells x 1,096 days).

## The story (reveal at the end)
- W-03: ~68% uptime (others ~97%) -> operational problem
- W-05: 50% water cut in Jan 2021 vs Jul–Dec 2022 for the rest -> subsurface problem
- Same symptom, different cause, different action.
- W-04 looks "small" only if the Sm3 conversion was skipped.

## Minute-by-minute
| Time | Block | Tip |
|---|---|---|
| 2:00 | Hook + Colab setup | Show the ugly vs clear chart. Don't start teaching until every pair has run the setup cell. |
| 2:15 | Import & inspect | Do the 🔮 predictions by show of hands. Game 1: first pair to find all 5 traps. |
| 2:55 | Clean & transform | Let them hit the 🐞 date error first, then explain `format="mixed"`. At 3:15, point stuck pairs to the 🆘 cell. |
| 3:30 | Break (10 min) | |
| 3:40 | Visualise | Enforce "title = finding". Do the decline curve live; relate to Arps from their reservoir course. |
| 4:20 | Mini challenge | 25 min, pairs. Walk the room; ask "what would you do about W-03 vs W-05?" |
| 4:45 | Share + close | 3 pairs present. Reveal answer. Point to stretch (data.gov.my, Volve). |

## AI rule
"Use AI if you like — but explain one line of the code to your partner."
