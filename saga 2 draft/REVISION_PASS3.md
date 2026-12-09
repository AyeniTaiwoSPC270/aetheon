# SAGA 2 REVISION PASS 3 (surgical, ledger-driven)

Everything in REVISION_BRIEF.md and REVISION_PASS2.md still applies (caps, lint, habits, 2,000-3,000 words, hook endings, no new characters/places/rules/powers, British spelling, ban list incl. no real-world month or weekday names in prose, no "May I"). Scores after pass 2: arcs 6.5-7.0. Author target: every arc average 8.5+ with NO category under 8. The author has approved: small changes to approved beats to give Aldric agency and use of his ability; a later line pass by the author.

## Why a third pass
Edits were made arc by arc with no shared facts, so errors crossed arcs. There is now ONE source of truth, in `saga 2 draft\ledger\`:
- `CONTINUITY_LEDGER.md` (master timeline, numbers, custody chain, who-knows-what, physical facts, names)
- `CANON_DECISIONS.md` (95 BINDING decisions; Saga 1 always wins)
- `CHAPTER_FIX_LISTS.md` (exact per-chapter edits and per-arc AGENCY BEATS, talking-head fixes, soft-ending fixes)
- `VOICE_EXEMPLARS.md` (verbatim Saga 1 lines, rhythm rules, banned lists, who-may-say-what)
The ledger may use month names or calendar dates internally. NEVER put a month name, weekday or calendar date in prose; use seasons and day counts ("nine days before midwinter").

## Your job
Read, in this order: your arc's section of CHAPTER_FIX_LISTS.md; CANON_DECISIONS.md (all of it: your chapters depend on decisions about other arcs); the parts of CONTINUITY_LEDGER.md your chapters touch; VOICE_EXEMPLARS.md (all of it); the reviewers' latest findings for your arc in `plan\ARCn_GATE_REVIEW_2.md`. Then, chapter by chapter:
1. Apply every listed edit with the smallest change that makes the chapter agree with the binding value. Use Edit for surgical changes; rewrite a chapter wholesale ONLY if the fix list or a reviewer-flagged weakness (talking-head, soft ending, agency) demands it. Keep the good lines and jokes.
2. Implement your arc's AGENCY BEATS and talking-head/soft-ending fixes exactly as specified (adapt wording; keep the hook types).
3. VOICES: every speaker must sound like their exemplars. Apply the 'who may say what' table strictly. The shared dry "I'd like / I'm told / noted / the face of a man who" register is the main reason scores are stuck. Replace it with each character's own rhythm. Narration: more concrete verbs, fewer "as if / like a / a man who" comparisons, shorter paragraphs, more dialogue, action carrying the point; no closing aphorisms.
4. After each chapter run, from `saga 2 draft`: `python aethon_lint.py chapters/chapter-NN.md`, `python habits.py chapters/chapter-NN.md`, `python wc.py` (>=2000, <=3000). All clean.
5. Do not touch chapters outside your arc EXCEPT when a binding decision requires a single-line change in another arc: then make that one-line change, run the three checks on it, and log it in your report under "cross-arc edits".
6. Write `plan\ARCn_PASS3_REPORT.md`: every fix-list item DONE / NOT DONE (why) with chapter; the agency beats implemented (chapter + 2 lines); chapters rewritten vs edited; cross-arc edits; before/after counts of "I'd like", "noted/on the record", "I'm told", "the face/air of a man who", and numbered speeches by non-Pell; anything you could not do and why. Do NOT score yourself.
7. Reply in under 120 words.

## RESTART NOTE (a first attempt died on a rate limit)
Some chapters were partly edited by the dead agents: Arc 1 Ch 1-6; Arc 2 Ch 16-17; Arc 3 Ch 31, 33, 34; Arc 4 Ch 46-48. Do NOT assume those are finished: re-check each against its fix-list items and finish them. APPEND a line to `plan\ARCn_PASS3_REPORT.md` AFTER EVERY CHAPTER (chapter number, items DONE/NOT DONE, lint/habits/wc result) so progress survives if you are cut off. Work in chapter order. If you can only finish part of the arc, finish whole chapters, never leave a chapter half-edited.
