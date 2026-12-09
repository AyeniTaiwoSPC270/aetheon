# SAGA 2 — DRAFT BATCH REVIEW (held for the author)

> **UPDATE 2026-12-06:** after your audit and fix prompt the chapters were revised twice (see `STATE.md` REVISION STATUS and `plan/ARCn_FIX_REPORT.md`, `ARCn_PASS2_REPORT.md`, `ARCn_GATE_REVIEW.md`). The chapter table, hooks and canon lists below describe the first draft and are partly stale. Fresh-reviewer scores before pass 2: 6.9 / 6.4 / 6.5 / 6.5 against an 8.5 gate. Pass 2 has not been re-scored.

**Status: complete first draft of all 60 chapters. Nothing is approved, and nothing outside `saga 2 draft/` has been changed.** `books/aethon/chapters/`, `vault/02-Chapters/`, the bibles, trackers, registry and chapter log are untouched.

All 60 chapters pass `aethon_lint.py` (Saga 1 caps) and measure at least 2,000 words by plain whitespace count. Total about 125,700 words (Saga 1 was 132,230). `_backup_before_tic_pass/` holds the chapters as they stood before I thinned "quite" (244 to about 110) and "very" (580 to about 200). Delete it when you are done.

## How to review

Read in order. Veto by chapter number. When you reply "approved" (optionally with per-chapter fixes or a 1–5 rating), I run the full /approved sequence for the batch: the two canon chapter locations and `index.json`, chapter-log entries, bible, tracker and registry updates, and the hook ledger. Anything under "Needs your decision" below is held, not applied.

## Chapters

| Ch | Title | POV | Hook |
|---|---|---|---|
| 1 | Second Year | Aldric | R |
| 2 | The Clause | Aldric | V |
| 3 | Fundamentals | Daran | S |
| 4 | No Seat at the Table | Thess | T |
| 5 | What Crest Can't Say | Aldric | Q |
| 6 | The Aunt | Aldric | R |
| 7 | Security | Ysen | T |
| 8 | Corvin Aske | Daran | Q |
| 9 | The Eastern Road | Aldric | V |
| 10 | Standing Orders | Aldric | T |
| 11 | The Breach | Ysen | V |
| 12 | Expelled | Thess | T |
| 13 | Getting Up | Daran | S |
| 14 | What the Aunt Saw | Aldric | R |
| 15 | The Desk | Kade | T |
| 16 | No Record | Aldric | R |
| 17 | Through the Door | Aldric | S |
| 18 | The Intervention | Daran | V |
| 19 | The Mark | Aldric | R |
| 20 | Doven's Answer | Aldric | V |
| 21 | The Maker | Aldric | Q |
| 22 | Wound Tighter | Aldric | T |
| 23 | What Crest Started | Aldric | S |
| 24 | Correcting Form | Daran | Q |
| 25 | After | Aldric | V |
| 26 | The Armourer's Shop | Aldric | R |
| 27 | Nothing That Sticks | Aldric | S |
| 28 | What It's Doing To You | Daran | T |
| 29 | The Pieces | Aldric | V |
| 30 | The List | Kade | T |
| 31 | Nothing Missing | Aldric | V |
| 32 | The Common Ring | Aldric | Q |
| 33 | First Blood | Daran | R |
| 34 | A Paladin's Questions | Aldric | V |
| 35 | The Agitator | Aldric | S |
| 36 | The Formal Channel | Aldric | Q |
| 37 | Inconclusive | Kade | T |
| 38 | Cracks in the Circle | Aldric | V |
| 39 | Alone by Choice | Daran | Q |
| 40 | The Answer | Aldric | S |
| 41 | What Solen Does With Anger | Solen | R |
| 42 | The Temptation | Aldric | V |
| 43 | Formations | Daran | Q |
| 44 | What Composure Costs | Lirien | T |
| 45 | The Cost | Aldric | S |
| 46 | The Hawk Rises | Thess | T |
| 47 | An Honest Question | Aldric | Q |
| 48 | Term's End | Aldric | V |
| 49 | Word From the Capital | Daran | S |
| 50 | Nothing Cracked | Crest | Q |
| 51 | Something in the Dark | Unnamed | T |
| 52 | A Letter, A Breath | Aldric | R |
| 53 | From Inside | Pell | V |
| 54 | The East Road | Aldric | Q |
| 55 | The Border Ignites | Ysen | T |
| 56 | The First Strike | Aldric | S |
| 57 | Steel | Daran | R |
| 58 | Brask | Aldric | V |
| 59 | Somewhere Out There | Daran | T |
| 60 | An Unseen Piece | Unnamed | Q |

Hook types follow the approved plan; no type repeats back to back, including across arc boundaries (Ch 1 is R, since Saga 1 Ch 60 ends on Q). In a few chapters the final paragraph lands more as a quiet image than as the planned type (see craft notes).

## NEW CANON I invented (all proposed; veto line by line)

**People and places**
- **Pell Tarrow** (surname); his aunt **Ketta Tarrow** (lupine, cord-maker and feather-worker, clerk to Kael); his father the ferryman (named only "Da"); the mixed settlement **Tallowmere** on the Kelmoor (stilt-houses, weaving-sheds, ferry-landing); the way-house **the Heron's Rest**; a **ring of twelve standing stones** in the hills where each elder's name-stone stands.
- **Ansel Grume** (armourer, Cinder Row); **Tobin Wick** (14, apprentice); **Garrit Sell** (the "agitator", ex-carter, Fairground Company); **"Mr Ames"** (the thin man's alias: lamp oil, southern lilt, left-handed); **Orlo Pyke** (Fenn's clerk, about 22); **Mr Whitlow** (Chancery examiner of hands); **P. Lacey** (junior secretariat clerk who wrote the honest receipt); Dowager Lady Marrow and Lord Thane at the supper; the Council guard captain (cropped head; "Haldane or Halloran" at Kelmoor).
- Forgehall: **Hale Dunmore**, **Tannis Brey**, **Garrick Rennick**, **Foss** (pie-table, keeper of the book), **Moll**, **Sorel**, **Captain Dessin** (Second Unit). The **Kettle** (Rest-evening duelling ground behind the forge sheds); **Smiths' Night** (lantern festival).
- Border: **Captain Vennor** (Kelmoor post), **Sergeant Maul**. Elves: **Ouen**, Thess's secretary and Lira Quillane's great-uncle.

**Objects and facts**
- The weapon: a plain steel blade with a flax-bound "avian" dressing; a **stamp (hammer-head over three dots)** under the grip on the tang; a forged manifest of 31 items (the real one had 30). Kael signs left-handed, so his name runs downhill; the forgery ran uphill.
- **The proof chain as drafted:** Ketta's letters → cord → stamp-roll → armourer's shop (ledger page torn left-handed) → Garrit's sworn statement to Pyke → Fenn → INCONCLUSIVE (Ch 40; Fenn records "not a finding of innocence… the file is not closed, only unfinished") → Solen's copies → Brask (Ch 58).
- **Halvon's letter** (Ch 27): "Cassian. All as discussed. The eastern party to the side; the Council to hold the stores, as customary. Article seven stands as printed. The matter is closed, and I'd be obliged if it were not reopened by anyone. B.H."
- **The supper** (Nessa, Ch 25): nine at table a week before the summit; the bound Accord on the sideboard; Veyra: "the delegation will be seated at the side, as agreed"; Isolde Croft's blue guest book with "Private. The text approved." Nessa keeps it (Ch 47–48).
- **Veyra's linen** (Ch 41): a cloth embroidered with a river and a V that wrapped the "kind" bread. Ties the thin man to Veyra's household.
- **Mint-bright crowns:** paid by the thin man (Ch 26), by the heel-dragging man at Ashford (Ch 52) and by whoever moves the child (Ch 60). One purse behind three threads.
- **The first strike** (Ch 55–56): lamp-oil fire thrown from the human side's north treeline by a left-handed man with a dragging foot. Not a spell. The Greyback only stood in the ford.
- **Grevan's sponsorship carries a condition** (Ch 49): every Steel pass this season is posted to the eastern line. **Daran's entry form** (Ch 57): "Family" left blank, "Keep" pencilled in the margin by Grevan at the gate.
- **Ch 59 warrant:** Dessin reads out Kael, Ketta, Pell and "a youth of Greyveil… slight, with white hair". Daran hears it; Corvin hears him hear it.
- **Ch 60:** a child of about six with a small warm grey stone and a hum, carried by a woman who has been "walked" for years, handed to a mild forgettable man. Unnamed, unconfirmed. You can read Oren Vask into it; nothing on the page says so.

**Rules and abilities**
- **Trace reading** (PROPOSED Phasite Application, Stage 1, sensing only; about seven seconds before the lid stirs; costs a nosebleed). Used in Ch 19 (cord), 26 (ledger edge), 35 (doorframe), 42 (iron gate), 52 (the crown coin) and 56 (the burned post). Maret's lecture (Ch 19) supplies the vocabulary.
- Existing spells only: Mana Bolt and Shell (Ch 23), Frost Lattice at full (Ch 44), Ysen's air corridors and hair-thin tripwire (Ch 7, 11, 55), Second Skin gaps (the wolfhound/mastiff, "aunt Lysbet"), Ki unnamed throughout Daran's chapters.

## Departures from the approved plan (small; flagged so you can reverse them)

- Ch 5, 25, 44, 40: cameos for Torval, Essa, Mireth and Ardell, plus a Varen beat in each arc (Ch 5, 22, 40, 47).
- Ch 12: Ketta gives Thess a knotted grey cord ("I owe you"); lightly paid off in Ch 46.
- Ch 13: Grevan speaks and names himself ("a flag, for me") instead of first speaking in Ch 18.
- Ch 31: the planted note uses the agitator's real initials, so it is both a gift and a snare.
- Ch 36: Aldric admits to Fenn that he traded a complaint "that wasn't mine". Solm hears it.
- Ch 38: Pell would have said yes; the wound is that he was not asked.
- Ch 47: Varen has read the copy in the drainage book and put it back. **This is a new threat thread** (Varen as a watcher with access to the evidence). If you don't want it, one paragraph in Ch 47 and one line in Ch 48 go.
- Ch 52: Maren tells Aldric not to come home; go east and let the follower follow.
- Ch 58: Brask appears on the page; Kael's stone is turned back; Aldric starts his own record ("1.").

## Needs your decision

1. **Pell:** surname, voice (numbered lists, the huff), element left unset (he casts nothing), Ketta as his lupine aunt.
2. **Ch 1 shed:** Aldric is told he was found as an infant, the shelves flattened in a ring, the door **barred from outside** by someone who knew the dawn. This is the canon answer the vault tracker already holds ("found as an infant"), plus the barred door. Not yet in any bible.
3. **Trace reading** as a Stage 1 application; the Mana Shell conflict and Ch 40 rank-letter problem from Saga 1 are untouched.
4. **Brask on the page** (his profile said off-page).
5. **Veyra's household as the thin man's employer** (Ch 41) and the shared mint purse (Ch 26, 52, 60). Aldric still never learns Veyra is Kade; his line in Ch 40 is that the man "the name belongs to" gives him "nothing at all".
6. **Ch 59 warrant** puts Daran's Unit one river from Aldric at the end of Saga 2; Saga 3's plan has them apart. Cheap to soften: drop the hair from the description.
7. **Doven's** reasons (Ch 20): fear of "something else", no allegiance hint. Check against your Saga 3 plan.
8. **Garrit's death and Fenn's "unfinished" file** are the Arc 3 low point; Saga 3 can reopen the file or not.
9. **Left open on purpose:** Lirien's mother is coming to withdraw her (Ch 44); Nessa will put the guest book on her mother's plate (Ch 48); Tobin still hides at Greyveil; Hale and Daran have mended (Ch 57).
10. **Unsettled names:** the Council guard captain, the creature's cave, Tallowmere's headman.

## Honest craft assessment (not the arc gate)

I have **not** run your arc gate (a fresh reviewer, average 8.5 or higher, nothing below 8). I wrote and lint-checked every chapter myself, so I cannot score them fairly. My own read:

- **Strengths:** a clear 60-chapter spine; Pell's friendship, hurt and return is the emotional line and it holds; the proof chain is varied (letters, forensics, a shop, a chase, a hearing, a lord, a ruling); each arc has a set piece; the Kade chapters give the reader the dread Aldric lacks; Daran's thread is the quietest and probably the cleanest.
- **Weaknesses you should expect to find:**
  - **House cadence.** The "It was X. It was Y." pattern (lint caps it; I rewrote around it, the rhythm survives), lists of three, and closing paragraphs that end on light, water or a door.
  - **Everyone sounds measured.** Solen, Solm, Fenn, Grevan, Ysen and Brask all speak in short, level, aphoristic lines. Rynn and Hale are the loud exceptions; the voice sheets' distinctions blur in long scenes.
  - **Repeated devices:** numbered lists (Pell, Ketta, Maren), "I'd like it noted", the huff, the nosebleed, counting. Each is a character mark; together they are a tic.
  - **Humour thins after Arc 2.** It is strongest in Ch 1–10. Rynn's goat and Doven's apologies carry most of the rest.
  - **Aldric is more reactive than active in Arcs 3–4.** The proof chain runs through Solen, Pyke, Fenn and Ysen; Aldric reads traces and loses. The plan asks that he lose at least once per arc; I'd want one active win for him.
  - **Some hooks land soft** (Ch 2, 6, 12, 29, 45): the planned type is there in intent, but the last paragraph is an image. A line pass would sharpen them.
  - **Tic counts across the saga:** "quite" about 110 after thinning, "very" about 200, "flat" about 155, "small" about 270.
- **Honest ceiling:** this is a strong first draft, not a 9/10. I'd expect a fresh reviewer to score it in the 7s on the Saga 1 categories, with Originality and Worldbuilding capped by locked canon, as the v0.1 plan noted. Reaching 9 needs your own line pass on voice and a hard cut of the repeated devices. I can do that arc by arc against your marked-up copy.

## Files in this folder

- `chapters/chapter-01.md … chapter-60.md` — the drafts (clean text; no speaker brackets).
- `plan/ARC1_PLAN.md … ARC4_PLAN.md` — chapter plans (open, want/obstacle/turn, reversal, hook, spell gate).
- `WORKING_CANON.md`, `STATE.md` — canon and continuity ledgers.
- `aethon_lint.py`, `wc.py`, `findtic.py` — tools used.
- `_backup_before_tic_pass/` — pre-thinning chapters (delete when done).
