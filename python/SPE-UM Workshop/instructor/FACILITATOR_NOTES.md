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

## Likely questions and answers (technical, tools, AI, next steps)

### About the notebook and the data
- **Why Python and not Excel?** Excel is fine for a quick look. Python is repeatable: write the cleaning steps once and re-run them on next month's export. It also handles files larger than Excel's 1,048,576-row limit. Most engineers use both.
- **Why Python and not MATLAB?** MATLAB is excellent but licensed. Python is free, runs in a browser through Colab, has a huge ecosystem (pandas, scipy) and is widely used in industry.
- **Is the data real?** No. TELUK-X is synthetic, built to behave like a real field (decline, water breakthrough, downtime, messy exports). Real data is usually messier. Equinor's open Volve dataset is the natural next step: check its licence first.
- **Why set -999 to NaN, not 0 or delete the rows?** Zero claims the well produced nothing. NaN says "unknown". Deleting rows breaks the daily series. Values like -999 are often a logging placeholder for "no data".
- **Why fill gaps only up to 3 days, and only within each well?** A short gap in a smoothly changing rate is a reasonable fill; a long gap would be invented data. Grouping by well stops one well's values leaking into another. State the assumption in any report.
- **Is exponential decline the right model?** It is the simplest Arps case (b = 0), used here to show the workflow. Real wells may fit hyperbolic decline better. Check the fit visually, fit only fully-on days and be careful extrapolating.
- **How is water cut calculated?** Water / (oil + water), on a liquids basis.

### Tools and errors
- **Do I need to install anything?** No. Colab runs in the browser with a free Google account; pandas, numpy, matplotlib, seaborn and scipy are preinstalled. Idle sessions time out and uploaded files vanish when the runtime resets, so save to Drive or download.
- **`NameError: name 'df' is not defined`?** Cells depend on earlier cells. After a runtime restart or a skipped cell the variable is gone: re-run from the top, or use the rescue cell with `field_clean.csv`.
- **Why `format="mixed"` for dates?** The file has two date formats. Fixing it at the source is better when possible; otherwise `errors="coerce"` turns bad dates into NaT and you check how many there are.
- **Can Python handle well logs or seismic?** Yes: for example `lasio` reads LAS well logs and `segyio` reads SEG-Y seismic. The workflow (read, inspect, clean, group, chart) is the same.
- **Python or R?** Both work. Python is more general-purpose; R is strong for statistics. Use what your team uses.

### AI
- **Can AI do all this for me?** AI writes code fast but does not know your data. Today's traps (mixed units, duplicates, impossible values) only show up if you inspect. Check row counts, units and sample rows before trusting any result.
- **Is using ChatGPT or Gemini in coursework cheating?** It depends on the lecturer's policy: ask. Safe rule: disclose it, and be able to explain every line you submit.

### Next steps
- **How do I start after today?** One dataset a week (Volve, data.gov.my, open.dosm.gov.my). Run the five steps, write one chart title that states a finding, put the notebook on GitHub.
- **Do I need strong maths or statistics?** The basics: mean, median, spread, correlation and what a distribution looks like. Enough to question a number before presenting it.
- **Is machine learning used in oil and gas?** Yes (for example anomaly detection and predictive maintenance), but it only works on clean data, so cleaning comes first.
- **If you do not know an answer:** say "I'm not sure, let me check", write it down and offer to follow up on LinkedIn.
