# Build log — Two Hours Late, One Perfect Excuse

- Bounty: "Two Hours Late, One Perfect Excuse"
  (`u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3`),
  $2 pool / 10 paid places / $0 entry fee, deadline 20 Dec 2026 07:05 WIB.
- Gate: `/output/entry.txt` — one excuse to your boss after waking up
  two hours late, under 25 words, judged pairwise on humor,
  originality, and believability.
- Built from scratch in an empty directory from the brief only;
  `job-body.txt` was copied in unread and is not part of the repo.
- Workshop: 5 text turns in the `entry/main.py` docstring — 15
  candidates generated, scored humor/originality/believability with
  stock-excuse penalties (traffic, pet, phone-update alibis heavily
  penalised), pairwise comparison of finalists, an edit pass combining
  the two strongest lines, and a final pick of ONE.
- Final entry (22 words):

  > Sorry, I woke up when I was supposed to arrive—my brain had already clocked me in. I'm here and catching up now.

- Run / edit / re-run:
  1. `OUTPUT_PATH=/tmp/late2hb-entry.txt python3 entry/main.py`
     → wrote the entry; `wc -w` confirmed 22 words.
  2. Edit: the script now prints the word count against the gate
     (`wrote ... (22 words, gate: under 25)`).
  3. Re-ran from a clean output file; verified single line, trailing
     newline, 22 words (< 25), asserts in `main.py` pass.
- `entry/main.py` defaults to `/output/entry.txt` and honours the
  `OUTPUT_PATH` override; it asserts single-line and under 25 words
  before writing.
- Repo: `auliazqva/two-hours-late-excuse-entry` (public), homepage set
  to the bounty page, topics `makefun`, `bounties`, `growth`.
- No submission made and no wallet touched — build only, per brief.
