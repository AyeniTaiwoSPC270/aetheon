# FINAL CONTINUITY A (Ch 1-30; Ch 31-35 skimmed)

All edits are single-sentence. After them, Ch 3, 5, 6, 8, 10, 14, 15, 18, 20, 26, 27 and 28 pass `aethon_lint.py` and `habits.py` (0 chapters over caps), and every chapter is still 2,000+ words by `wc.py`.

## 1. Errors found and fixed

| Ch | Quote (before) | Problem | Fix applied |
|---|---|---|---|
| 5 | Pell: "They're only just there." | Ch 5 is 4 Sept; the delegation does not reach Wrenhollow until 8 Oct (Ch 4). | "They've only just set out." |
| 6 | Pell: "She told me this part. It was bound before they got there." | Letter #1 is the first thing he has heard from her, so "told me" contradicts it. | "She's pressed so hard here it's nearly through the page." |
| 10 | Aldric "had the aunt's letter buttoned inside his coat" | Pell has not yet consented, and the ledger says the original stays with Pell. | "...the aunt's letter, lent for the night, buttoned inside his coat." |
| 14 | "Rynn's brace was off." | Brace is worn all year (Ch 9 and 19 on, Ch 20, 21, 25 on; off only in Ch 48). | "Rynn held his braced arm carefully with the other..." |
| 15 | Kade: "he had stamped the register himself... By dawn Lacey had a new desk... a post in the north" | Two errors. The stamped object is the courier's receipt slip in the tray (Ch 16, 17), not the register. And "by dawn" puts Lacey's move before the breach, but Ch 16 and the ledger say the morning after the breach. | "stamped the courier's slip in the tray himself... By the morning after the breach Lacey had..." |
| 18 | "He took the practice blade from the rack. The cheap one... the one he'd walked in with." | A rack blade and his own blade at once. D48 says it is his own, which Grevan then hands to Bracken. | "He took his own blade from the rack: the cheap plain thing with the wrapped grip..." |
| 20 | Ranger walked the Kelmoor ford "the next valley up from Tallowmere, a mile above the weaving grounds"; Solen asks the distance and gets "The next valley up." | Conflicts with the 300 yards across the river between the Kelmoor tower and Tallowmere (ledger section 5). | Dropped "next valley up". Answer is now "Close. Across the river, and a mile up." |
| 26 | Tobin: "the man in the grey coat with the *composure*" | Merges the thin man (grey coat) with Veyra (composure, no grey coat). | "the lord with the *composure.*" |
| 27 | Ch 23 ends with "His lordship will see you at first bell." | The summons was never paid off. In Ch 27, Halvon approaches Aldric as if for the first time. | Halvon now says: "I sent for you at first bell and was told you were with a patient. I forgave it." |
| 28 | Daran: "the half-wolf business" | D14 cut the drill news, so this is a leftover. The carter only reports "business with a lord's son". | "the lord's-son business" |
| 28 | Daran: "in a barracks with a cheap blade" | Bracken kept the blade (Ch 18, 24). In Ch 33 Daran takes a blade from the rack. | "with a rack blade" |
| 3, 8 | Forgehall bottom-five boy "Wick" | Same surname as Tobin Wick (Ch 26, 30, 52), a different person. | Renamed Forgehall's boy "Pruitt" in Ch 3 and Ch 8. Nothing in Ch 31-60 refers to Forgehall's Wick (grep). |

Checked and found consistent, with no edit:
- Day arithmetic: 97 days from 22 Sept to 28 Dec; 66 days from 23 Oct; "Nine days" from 19 Dec; Tobin's "every sixth day"; the four-day stakeout on 22 Dec; the warning's courier timeline; Ch 16's 40 + gap + 40 register layout.
- Counts: 62 and 42 (Ch 3, 13); 12 doors and 13 (Ch 7); 30 items and 31 (Ch 11, 14); 8 at the Croft table (Ch 25); 412 hammers (Ch 21); the nine pieces plus Tobin's account (Ch 29); 17 and 18 items (Ch 31).
- Handedness (Kael, the thin man, Rynn, Pell's left arm), Varen's dark hair, the two cloaks, the three beasts, Halvon's grey coat, and "section thirty-six".

## 2. FOR THE OTHER HALF (Ch 31-60: do not edit here)

1. **Ch 34** ends with the three of them at the window looking "at a wall three hours' walk off", meaning the white wall of the Crown District. Ch 17 and the ledger put the Crown District about one hour down the mountain. Valdris Prime's south gate is the three-hour walk. Change to "an hour's walk off", or have the view reach Prime.
2. **Ch 34**, Ysen's statement summary: "Raider came from the north." Ch 11 and 12 say he came out of the crowd on the steps, and her thread showed he crossed the north end first. Suggest: "Raider crossed my thread at the north end, then came out of the crowd."
3. **Ch 15 / Ch 37 / Ch 40**: Lacey is now consistently moved "the morning after the breach" (Ch 15 and 16). If any later chapter says Lacey was moved "by dawn" or before the closing, change it. The grep of Ch 31-60 found nothing.
4. **Ch 52 and any Kelmoor/Tallowmere chapter**: Ch 20 now says the ford is across the river and a mile up from the weaving grounds, matching the 300 yards across at the tower.
5. **Forgehall "Wick"** is now "Pruitt". Ch 43 and 49 name the bottom five or the Reserve by name; if either used "Wick", change it. The grep found none.

## 3. Five weakest seams (not fixed, because they need a larger edit)

1. **The green book on Lady Isolde Croft's sideboard on the last night of September (Ch 25).** The binder was paid "five days before the summit opened" (about 3 Oct), and the title leaf is dated 1 Oct (Ch 4, 12). The same book therefore existed before it was dated or paid for. A date or "paid on delivery" line is needed in Ch 12, or the supper moved to early October.
2. **Ch 14, same-morning arrival.** Ketta's baker's-table letter, written the evening she was put on the road (2 Dec), is in Hob's hand at dawn on 3 Dec, together with the pinned finding. This is very fast for a carter. A "two days" shift in Ch 14 would fix it, but Ch 16, 17 and 37 are keyed to 3 Dec.
3. **Ch 14, Pell's "Seven."** He says "Seven" aloud when Aldric counts the lid, though the ledger says Pell is not told of the lid until Ch 19. It reads as him noticing the count, but a reader may take it as knowledge.
4. **Ch 9 slip timing.** Doven says the notice went up the night of the sighting and was withdrawn "the next morning", "eleven hours apart". Solen then reads the slip as dated and timed the morning of the sighting, before it. The puzzle works, but Doven's "same hand did both, eleven hours apart" does not cleanly agree with Solen's reading.
5. **Ch 27 first-bell patch.** Halvon's first-bell summons from Ch 23 is covered by one line. Ch 25 (17 Dec) never shows Aldric being told he was sent for or declining. Also, Ch 20's "He said four things. I counted" for Pell at the Magistrate's office undercounts what Pell says in Ch 17.
