#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Bounty slug: u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3
Gate: /output/entry.txt holds one excuse to your boss after waking up
two hours late, under 25 words, judged pairwise on humor, originality,
and believability.

Workshop (text-only, from scratch)
----------------------------------
Turn 1 — generate 15 candidates:
  1. Sorry I'm late—my alarm and I are in couples therapy; it chose
     silence today. I'm here now, fully awake and ready.
  2. I set three alarms; apparently they formed a union and negotiated
     a later start. I'm in now and catching up immediately.
  3. My phone updated overnight and moved my alarm to a timezone with
     better work-life balance. I'm here and on it.
  4. I woke up two hours late because my dream had a meeting that ran
     long. I'm here now—no agenda, just work.
  5. Sorry—my snooze button filed for overtime and won. I'm awake,
     here, and I'll make up the time today.
  6. Traffic was a nightmare and every light was red. I'm here now
     and I'll stay late to make up for it.
  7. My dog hid my shoes, then sat on them like a trophy. I'm here
     now and catching up as fast as I can.
  8. My alarm went off, I negotiated, and I lost. Two hours later,
     I'm here and ready to earn back the morning.
  9. I slept through my alarm so completely it probably feels ignored.
     I'm here now and will stay late to cover it.
 10. Sorry—my bed staged a very convincing hostage negotiation. I'm
     free, caffeinated, and catching up now.
 11. My alarm did its job; I simply promoted snooze to manager. I'm
     here now and taking responsibility—plus extra hours.
 12. I woke up at the time I was supposed to arrive, which is
     efficient in exactly the wrong way. Catching up now.
 13. Sorry—Daylight Saving Time ended in my bedroom only. I'm two
     hours behind but working double-speed to catch up.
 14. My cat sat on my phone, muted the alarm, and looks unrepentant.
     I'm here now and making up the time.
 15. I dreamed I was already at work, so my brain clocked me in
     early. Reality disagrees; I'm here and catching up.

Turn 2 — score humor / originality / believability (each /5), with a
stock-excuse penalty subtracted from the total:
   1: 4/4/3 = 11, stock 0  -> 11   (couples therapy: fresh, plausible-ish)
   2: 4/3/3 = 10, stock -1 ->  9   (alarm union: familiar anthropomorphism)
   3: 4/3/2 =  9, stock -2 ->  7   (phone update: classic tech alibi)
   4: 4/4/3 = 11, stock 0  -> 11   (dream meeting: neat, slightly cute)
   5: 3/3/3 =  9, stock -1 ->  8   (snooze overtime: well-worn)
   6: 1/1/4 =  6, stock -3 ->  3   (traffic: pure stock, also off-brief)
   7: 3/2/2 =  7, stock -2 ->  5   (dog ate/hid it: stock pet alibi)
   8: 4/4/5 = 13, stock 0  -> 13   (honest negotiation, fully believable)
   9: 3/3/5 = 11, stock 0  -> 11   (honest, gentler joke)
  10: 4/4/3 = 11, stock -1 -> 10   (hostage bed: vivid, a bit theatrical)
  11: 4/3/4 = 11, stock -1 -> 10   (snooze promoted: good, known shape)
  12: 4/5/5 = 14, stock 0  -> 14   (wrong-way efficiency: dry + true)
  13: 3/3/2 =  8, stock -1 ->  7   (DST bedroom: clever, clearly false)
  14: 3/2/3 =  8, stock -2 ->  6   (cat muted alarm: stock pet alibi)
  15: 5/5/4 = 14, stock 0  -> 14   (brain clocked in: funniest image)

Turn 3 — pairwise among finalists 8, 12, 15 (and 4):
  12 vs 15: 15 wins humor (clocked-in brain is a picture); 12 wins
    believability (it is literally what happened, no dream claim);
    originality tied (both phrasings feel unborrowed).
  12 vs 8:  8 is warm and accountable, but "negotiated and lost" is
    a shape judges have seen; 12's wrong-way efficiency is sharper.
  15 vs 8:  15 wins humor and originality; 8 wins believability.
  4 vs 15:  both dream-based; 15's clock-in beats 4's long meeting.
  Verdict: 12 and 15 are complementary, not rivals — 12 supplies the
  honest fact, 15 supplies the image. Combine them.

Turn 4 — edit the combination for a boss, not a stage:
  Draft: "I woke up when I was supposed to arrive—my brain had
          already clocked me in. I'm here and catching up."
  Fixes: lead with "Sorry," (an excuse to a boss needs the apology
  first, not buried); end with "now" so the recovery is present-tense
  and concrete; keep one joke only — a second gag would read as
  not taking the lateness seriously. No invented traffic, pet, or
  phone failure: believability is the honesty itself.

Turn 5 — final check and pick ONE:
  Final line is 22 words (under the 25-word gate), one apology, one
  original image, zero stock alibi, and it closes on catching up —
  which is what a boss actually wants to hear. Picked over pure 12
  (drier, less memorable) and pure 15 (funnier, less grounded).
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I woke up when I was supposed to arrive—my brain had "
    "already clocked me in. I'm here and catching up now."
)


def main() -> None:
    words = ENTRY.split()
    assert len(words) < 25, f"entry must be under 25 words, got {len(words)}"
    assert "\n" not in ENTRY, "entry must be a single line"

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output_path} ({len(words)} words, gate: under 25)")


if __name__ == "__main__":
    main()
