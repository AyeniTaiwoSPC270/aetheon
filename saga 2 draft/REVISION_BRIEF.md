# SAGA 2 REVISION BRIEF (shared by the four arc revisers)

Working folder: `C:\Users\FEYISAYO ATINUKE\Downloads\aetheon\saga 2 draft\` (call it DRAFT). Chapters: `DRAFT\chapters\chapter-NN.md`. A backup of the pre-revision chapters is in `DRAFT\_backup_before_revision\` (read-only; never edit).

You revise ONE arc of the 60-chapter Aethon Saga 2 draft, in place, chapter by chapter. A review scored the draft 7/10 and an error audit found continuity errors. Target: 9/10 and zero continuity errors against Saga 1. The author has said "do everything, I'll review later": all proposals in this brief are APPROVED. Do not ask questions; do the work.

## Sources of truth (read what you need, do not skim blindly)
- Saga 1 FINAL text: `C:\Users\FEYISAYO ATINUKE\Downloads\aetheon\books\aethon\chapters\00NN_*.md` (60 files). It wins over every other document about Saga 1. Key files: 0003 (Daran: "It didn't look like you."), 0024 (Crest on the east stair LANDING by a window, standing; "Now we're both liars."), 0029–0030 (Dross), 0038 (arena passage: Lord Halvon, Aldric stands by a coil of rope, Halvon's eyes rest on him), 0048, 0052, 0057, 0059–0060.
- Plan: `DRAFT\plan\ARC1_PLAN.md`..`ARC4_PLAN.md`; canon notes `DRAFT\WORKING_CANON.md`; ledger `DRAFT\STATE.md`; approved beats `C:\Users\FEYISAYO ATINUKE\Downloads\aetheon\vault\00-Bibles\saga-2-bible-complete.md`.
- Voices: `C:\Users\FEYISAYO ATINUKE\Downloads\aetheon\vault\05-Voice\character-voice-sheets.md`; the pack voice sheet `AETHON_SAGA2_AGENT_PACK\CHARACTER_VOICE_SHEETS.md`; and the approved sample lines below.
- Spell registry (Mana Shell/Bolt rules): `vault\03-State\spell-registry.md`.
- Error audit and the original revision prompt: `C:\Users\FEYISAYO ATINUKE\Downloads\Saga2_Error_Audit (1).md`, `...\Saga2_Fix_Prompt.md`.

## Ground rules
1. Revise the existing text. Keep plot, chapter order, POVs, hook types. Do NOT start over and do not change any chapter outside your arc (except none).
2. No new character, place, rule or power. The only approved new content is listed under "Approved decisions" below. If something else seems needed, find a way inside the existing cast, and list it in your report under "Needs author".
3. Each chapter stays 2,000–3,000 words by plain whitespace count (`python wc.py`). Replace cut description with action, dialogue or consequence; never just shrink.
4. British spelling. No real-world months or weekday names. No chapter numbers in prose. No "two years/terms". No "Phasite"/"Unbound". Orin Vael never on the page. Aldric never learns Veyra is Kade. Never write "May I" (the lint reads it as a month): use "Might I" or "Can I".
5. Chat-draft speaker brackets are NOT used in files. Clean text only.
6. Format unchanged: `# Chapter N: Title` / `### Saga 2, Arc A` / `---` / `— POV —` / prose / `*End of Chapter N*`.

## Prose habits (the biggest weakness). Per chapter, after your revision:
- "quite": 1 at most
- "as a man / as one / as a person / as someone who…" comparisons: 1 at most
- "like a / like an / like the…" similes: 3 at most
- "a great …": 2 at most
- "for a long time / a long moment / for a long…": 1 at most
- No "It was a… It was… It was…" chains (three or more consecutive sentences starting "It was")
- "It was not X. It was Y." at most once
- No a/an errors
Check with `python habits.py chapters/chapter-NN.md` (counts vs caps) and `python aethon_lint.py chapters/chapter-NN.md` (must PASS). Run both from DRAFT. Iterate until both are clean and `python wc.py` shows ≥2000.
Also: SHORTER paragraphs; MORE dialogue; interior thought tied to action, not floating reflection; CUT closing aphorisms and "light on water / a door closing" end-images. Prefer concrete, specific verbs and nouns over "very / quite / small / flat / dry / level / gravely". Vary sentence openings.

## Chapter contract (every chapter)
- Open in motion (conflict, question, oddity or a joke in the first 1–3 lines).
- An active want, an outside pressure, a turn.
- **End on a hook of the planned type (R reveal / V reversal / S setback / T threat / Q question). Never end on a quiet image or reflection.** The last paragraph must contain the reveal/reversal/setback/threat/question itself, in action or dialogue. Hook types per chapter are in the plan files and STATE.md; do not change them.
- At least THREE jokes that land per chapter (dry, in the margins of tension; Rynn/Hale/Doven/Solen/Grevan/Varen/Aldric carry most; Crest and Kade chapters get dark/ironic ones).

## Approved voice sample lines (apply; make speakers sound DIFFERENT)
- Rynn (loud, concrete, physical): "I'm *sitting* on the stair. It's got a draught in it. It's got opinions." / "I'd like a snack. I'd like two. I'd like one that's a different shape." / "If I fall off this I want it in the record that the *wall* started it."
- Solen (numbers, exactness): "Eleven pages, three hands, one ink. The ink's the problem." / "Not 'a lot'. Forty-two. I'll show you the column." / "I'm not worried. I've counted the exits and there are two."
- Pell (starts near-silent, grows; numbered lists in speech from Arc 3): Arc 1 "Hm." "It smells wrong." Arc 2 "That's three lies. Fourth's the bread." Arc 3 "One. I'd have said yes. Two. You didn't ask." Arc 4 "I have a thing to read. It's long. I'll number it."
- Dross (flat, tired, sparing): "Folder's moved." / "Not my job. Do it anyway." / "They fail the ones who notice." / "Shelf nine. Don't touch the red one."
- Crest (never lectures): "Lucky." / "I'd rather not." / "You didn't hear that." / "Don't."
- Josse (very few words): "Rule holds." / "Hold." / "Eat." / "Boots. Left heel."
- Solm (level, warm, self-mocking; talks in full tired sentences, never proverbs): "I once tidied a whole faculty meeting, mid-quarrel, so nobody would see my hands shake." / "Later, Vane. Not tonight."
- Fenn (procedural, slow, dry; counts clauses): "Sit. The tea is terrible. I am told it is historic." / "A file leans, Mr Vane. This one does not. I find that worrying." / "It is entered as an accident."
- Grevan (plain, oblique, domestic; food and weather): "Sit. Eat. I'll tell you after." / "It's a pie. It's rather good, as doors go." / "My hip says rain. My hip is usually right and never kind."
- Ysen (clipped, precise, furious under control; short sentences, numbers): "Twelve minutes. Why twelve." / "I count. It's what I do when I'm angry." / "I'm being rested. I'm not being fooled."
Adults must NOT all deliver dry proverbs. Give each a different rhythm.

## Approved decisions (author's section H: all KEEP; plus these proposals)
- KEEP: shed door barred from outside (aldric carried in); "Varek" named once in Ch 15; the vouch-slip rule; ninth-seat reminder in Ch 40; Pell's element unset, voice as above; all names already in the draft EXCEPT the two renamed already (Magistrate **Ewan Fenn**; legend **Pip Holloway**). Already applied across all files.
- **Dross (Saga 1 canon):** a thin, dark-haired STUDENT repeating the year he failed in Maret's class; works evenings as a shelf boy in Records; flat, tired, sparing speech; "They fail the ones who notice." No adult clerk, no "six years".
- **Lord Halvon (Ch 22):** Aldric already stood near him in the arena passage (Saga 1 Ch 38); he recognises him, the pale eyes, "Mercy is a tax."
- **Daran (Ch 28, 39):** in the market he said exactly one thing, "It didn't look like you," and it was the wrong thing. Daran is the explainer/theoriser: he talks too much, not too little.
- **Crest and the Records lie:** the shared lie ("Now we're both liars") and the landing by the window (he stood, hands on the sill) must be remembered by Crest and Aldric. Used lightly in Ch 5 (one exchange), 22 (Crest's "don't" look), 23 (Aldric's failure is doubled), 27 (Halvon: "my son tells me you keep other people's secrets"), 50 (Crest goes to the same landing window, standing).
- **Mana Shell (Ch 23):** the registry says a shell absorbs a Mana Bolt. Make it obey: in Bavel's pair drill the whistle drops all shells for the swap (a two-count). Crest fires at full on the half-beat into the gap, so the bolt hits bare. Bavel: "That was not your count." Pell's shell was never broken.
- **Halvon's letter (Ch 27):** Halvon does not write a copy on the spot. He sends for his secretary, who brings the letter-book and makes a true copy under Halvon's seal while they wait. Halvon considers it harmless. Nobody later calls it "stolen" (search Ch 27–30, 37).
- **Ch 26 buyer payoff:** end Ch 26 with them taking Tobin out through the back yard at once (Rynn carries his bag; the ledger comes too). Ch 29 gets a short on-page stakeout on the sixth day: Aldric and Solen on the roof opposite; the thin man arrives, tries the door, asks the farrier, who says a white-haired gentleman took the boy; the thin man raises his hat toward the street. Keep Ch 29's V hook (files requested).
- **Trace reading cost/limit:** it reads only force actually applied to an object, never intent. At least once (Ch 35) he reads the wrong hand (two people touched the doorframe) and must correct himself. Visible nosebleed each time. Others see it (Ch 56).
- **Forged note payoff:** Ch 36 Solen's original forged page goes in the packet; Ch 37 Kade's duplicate "found in the chimney"; Ch 40 Fenn records that the examiner of hands (Mr Whitlow) found BOTH forgeries and the manifest signature to be by one hand, not Solen's: result (clears Solen) and cost (Solen's name is now in a public finding as "named in a forged document"; his father's counting-house loses a Council contract, mentioned in Ch 48).
- **V cloth payoff:** Ch 54 Ketta, shown the cloth, identifies the grey thread as the livery of the Council footmen at Wrenhollow; Ch 58 Pell lays it on the stone and a woman recognises the footmen's grey. Aldric never learns whose house the V is.
- **Ch 42:** put a Council duty officer (young, unnamed) in front of him at the gate; the iron *sings* under his palm for a few seconds before he shuts the lid at nine; the officer says "Was that a threat?"; Aldric says "No." Consequence in Ch 45: Solm: the Council duty officer reported "iron singing at the gate".
- **Ch 56 consequence:** the Council officer writes up Aldric's "rite" at the post; Ch 59's warrant adds "interfered with Crown property by unlawful sorcery".
- **Ch 20:** remove every hint of fear of "something else" or allegiance. Doven's refusal is purely institutional: his post, his pension, his own cowardice, said with apologies.
- **Ch 18 vs Ch 13:** Ch 13 stays "he will not yield". Ch 18's new job: he is exhausted, Rennick offers an honourable way out (yield, and it's recorded a draw, nobody shamed); Daran actually opens his mouth to take it; Grevan's hand stops the word and the blade; V: "That wasn't yielding. That was a man negotiating with a floor. Tomorrow before the bell. Bring nothing."
- **Ch 1:** drop the "two friends, in a lifetime" joke (Wyla reacts to the block-capital letter instead); add the shed-door sensing (two or three lines in Ch 1: at the shed door he lays a palm on the old planks and feels how heavily it was shut, and puts it down to nerves) so Ch 19's recall is true.
- **Ch 2:** delete Pell saying his aunt travels with Kael (Ch 6 reveals it). End on the reversal "they invite them so nobody can say they weren't consulted", not on a scenic beat.
- **Ch 3:** Corvin appears only as an unnamed straight-backed boy until Ch 8; remove Daran's knowing "seventh… first by month's end". End on a Setback with a clock: the bottom five are struck off at midwinter; Daran is last.
- **Timeline of the warning (Ch 10, 15, 16, 37):** Solm sends it two days before the closing session; it reaches the Secretariat at dusk the DAY BEFORE the closing session; Lacey's receipt is dated that evening; Kade (Ch 15, 37) and Fenn (Ch 37) say exactly that.
- **Garrit (Ch 32 vs 35):** he was a carter, then three seasons in the Fairground Company (not ten years). Fix Ch 35's "ten years".
- **Ch 46:** Lira Quillane is Thess's great-niece; Ouen is Thess's secretary; Lira writes to "Master Ouen", not "uncle".
- **Ch 48:** remove Aldric's thought of Maren's "don't come yet" (her letter only arrives in Ch 52).
- **Ch 53:** Pell does NOT know what Aldric said privately to the Magistrate (Ch 36); remove it. Brask is "the Warden in the hills, who doesn't take sides", not "an old lord".
- **Ch 59:** "Ninth day of the march" throughout (no "three weeks"); the Second Unit was a hundred at Ch 56; with the thirty-one new Steel it is about a hundred and thirty men in the yard.
- **Ch 34:** Ysen quotes the actual thirty-five-word Crown notice, or says "I counted: thirty-five. It says nothing in thirty-five," and quotes the opening only.
- **Ch 39:** Aldric "was the only person who did not mind that he talked too much".
- **Ch 50:** Crest stands at the landing window (Saga 1 Ch 24). Replace the closing reflection with a concrete act and a Question hook.
- **Ch 52:** end on the coin reveal (R), not on "Go east, it was plain". Move the breath beat earlier.
- **Ch 57:** end on a Reveal, not the lantern image. (E.g. the reverse of the entry form: Grevan's pencilled "S. road, 2 days. See me." dated before the gate: he had walked out to watch the boy come in.) Keep Hale's pie scene before it.
- **Ch 58:** end on a Reversal: Brask's last line turns the victory over (the stone is turned; the notice is still the notice; and there is now a warrant). Keep Aldric's "1." as a mid-scene action.
- **Ch 45:** ends on the Setback, not on the quiet last paragraph.

## Process
1. Read the plan row and the current chapter and the audit/prompt items for it. Read the Saga 1 source where the brief cites it.
2. Rewrite the chapter in place (use Write for the whole file when changes are heavy; Edit for light ones). Keep what works: strong lines, jokes, the structure.
3. `python aethon_lint.py chapters/chapter-NN.md` (PASS), `python habits.py chapters/chapter-NN.md` (no cap exceeded), `python wc.py` (≥2000, ≤3000). Fix and re-run until clean.
4. After the arc: run all three over the arc's chapters and write `plan/ARCn_FIX_REPORT.md` (n = your arc number) containing: (a) the habit counts per chapter after revision; (b) EVERY fix from the audit/prompt that touches your chapters as DONE or NOT DONE with the chapter number and one line; (c) any new named person/place you were forced to introduce (should be none); (d) anything you could not fix and why ("Needs author"); (e) the final ending hook of each chapter in one line each, to show it is a hook, not an image. Do NOT score the arc yourself and do not claim the 9/10 target is met.
5. Do not touch STATE.md, the review file, or other arcs' files. Report back in under 200 words: which chapters done, anything not done.
