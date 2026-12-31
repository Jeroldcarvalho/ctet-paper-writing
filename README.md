# ctet-paper-writing

CTET Paper 2 (Classes 6–8, Mathematics & Science) preparation: self-scoring practice tests and the tools used to build them.

## Contents

| Path | What it is |
|---|---|
| `practice-tests/` | Self-scoring practice papers (`.xlsx`). Pick an option for each question, set SUBMIT to YES, and the sheet marks every answer and totals each section. |
| `scripts/` | Python (openpyxl) scripts that generate those workbooks |
| `data/` | Transcribed questions, answer keys and practice responses used by the scripts |
| `notes/` | Score log and the answer estimate for the 13 Dec 2026 exam |

### Practice tests

- `CTET_CDP_Mock_Test.xlsx`: 30-question Child Development & Pedagogy mock
- `CTET_P2_1March2026_Set1_Full.xlsx`: full 150-question paper (1 Mar 2026, Set 1)
- `CTET_P2_7Feb2026_CodeY_Full.xlsx`: full 150-question paper (7 Feb 2026, Code Y)
- `CTET_P2_14Dec2024_SetF_CDP_MathsSci.xlsx`: CDP plus Maths & Science, 90 questions (14 Dec 2024, Set F)

### Rebuilding a paper

Requires `pip install openpyxl`. Run from `scripts/`:

```bash
python3 build.py ../data/F_q.txt F "CTET P2 14 Dec 2024 Set F" ../practice-tests/out.xlsx "Dec 2024 Paper (Set F)" 1
```

The arguments are: question file, set code (a key in `data/keys.json`), title, output path, sheet name, a comma-separated list of passage questions, and optionally the Language II note.

`ms.py`, `eh.py`, `full.py`, `keys.py` and `parse.py` also run from `scripts/`. `parse.py` and `keys.py` need the extracted past-paper text, which is not kept here.
