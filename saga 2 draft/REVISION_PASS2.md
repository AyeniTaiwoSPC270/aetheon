# SAGA 2 REVISION PASS 2 (addendum to REVISION_BRIEF.md)

Everything in REVISION_BRIEF.md still applies (caps, lint, habits, 2,000-3,000 words, hook endings, no new characters/places/rules, British spelling, ban list). Pass 1 made the arc pass lint but a fresh reviewer scored it 6-7 average (gate is 8.5, nothing below 8). Your arc's review is `plan/ARCn_GATE_REVIEW.md` (n = your arc). Read it FIRST. This pass fixes what it found.

## Rules for this pass
1. **Verify before you fix.** For each continuity error the reviewer lists, check it against the chapter text and the Saga 1 FINAL text (`C:\Users\FEYISAYO ATINUKE\Downloads\aetheon\books\aethon\chapters\`). If the reviewer is wrong, say so in your report and do not "fix" it. If right, fix it.
2. **Voice differentiation is the biggest score lever.** Every speaker currently uses the same dry "I'd like it noted / I'm told / One. Two. Three." register. Hard rules:
   - Numbered "One. Two. Three." speeches belong to Pell (and Ketta/Maren in letters) ONLY. Strip them from every other speaker.
   - "I'm told", "I'd like it noted", "on the record", "I'd like": at most ONE use per chapter in total, and only from Rynn (noted/record) or Solm ("I did not hear anything. I'd like that recorded." once, Arc 1-3). Everyone else: remove.
   - Give each adult a different rhythm: Solm = long, tired, self-mocking sentences, no aphorisms; Fenn = short procedural clauses, questions, no wit; Grevan = concrete food/weather/body talk, one idea per line; Ysen = clipped fragments with numbers; Kade/Veyra = warm, flowing, over-courteous, apologetic; Bracken = barked orders; Brask/Kael = slow, plain, earthy; Thess = formal long sentences; Ironroot = blunt.
   - Rynn: loud, physical, concrete, comic. Solen: numbers. Crest: never lectures; 3-6 words. Dross, Josse: sparing.
3. **Similes:** keep "as if / as though / like a" to the caps in the brief and cut the "as a man who…" family. Replace with concrete action.
4. **Static or repeated scenes:** where the reviewer flagged duplicate "read a letter and deduce on the stair" scenes (Ch 2, 6, 9, 14) or two grind scenes (Ch 3, 13), change the *setting and method* of at least two of them (move a conversation to a place with motion: a cart, a roof, a kitchen, a market; let a character DO something while talking) without changing beats or adding people/places/rules.
5. **Aldric must act.** Where he is reactive across a stretch, give him one concrete, active choice or small win inside the existing beats (e.g. he tries something, even if it fails or is used against him).
6. **Endings:** every chapter's last paragraph must contain the planned hook type in action or dialogue. Rewrite any ending the review calls soft.
7. Keep all the already-fixed items from pass 1 (Dross as student, Halvon recognised, Mana Shell obeys registry, Tobin out through the back yard, forged-note payoff, etc.). Do not undo them.
8. After revising, run `python aethon_lint.py`, `python habits.py`, `python wc.py` on every chapter you touched; all must be clean; 2,000-3,000 words.
9. Write `plan/ARCn_PASS2_REPORT.md`: for each reviewer-listed continuity error, DONE / REVIEWER WRONG (why) / NOT DONE (why); the chapters you rewrote; counts of "I'd like", "noted", "I'm told" and numbered speeches before/after across your arc. Do NOT score yourself.
10. Reply in under 150 words.
