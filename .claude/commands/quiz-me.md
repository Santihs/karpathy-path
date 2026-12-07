# /quiz-me — Retrieval practice round (FSRS-lite + generation-first)

<!-- Steps 1, 3 (generation-first core), 4 (grading), 5 (SM-2 scheduling), and 6
     (end summary) below are the shared core synced from
     quiron/templates/commands/quiz-me.md — keep them in sync with that file.
     Everything else here is this vault's own extension (live Anki deck,
     self-explain, quiron evidence wiring). -->

Read `00-Meta/progress.json` for phase/topic context. Read all flashcard-style
files in `04-Quiz-Bank/` (plain `Q:` / `A:` pairs — skip exercise-sheet files
that have no `Q:` lines, e.g. worked-problem sets). This covers the frozen
archive files; for the live `04-Quiz-Bank/karpathy/` deck (one file per card,
synced to Anki) apply the same due-date/interleaving/self-explain logic below
using each card's own review history in Anki instead of an `srs:` comment —
if asked to quiz from that folder, just walk the cards themselves since Anki
owns scheduling there.

1. For each `Q:`/`A:` pair, parse the trailing
   `<!-- srs: ease=X interval=Y due=YYYY-MM-DD lapses=Z last_seen=W -->`
   comment. No `srs:` line = never seen = `due=today`, top priority.

2. **Select questions, interleaved by topic**: build the due pool (`due <=
   today`), most-overdue first within each topic as the priority signal.
   Then group the pool by primary topic tag (first non-`phase-N` tag) and
   round-robin across groups when filling the round — no two consecutive
   questions should share a primary topic tag, unless fewer than 2 distinct
   topics are due (then just go most-overdue-first, interleaving isn't
   possible with one topic). Prefer topics where `progress.json` confidence
   < 3 or `last_tested` is oldest when there's a tie within a group. Cap at 5
   per round. If nothing is due, tell the user what's coming up next
   (soonest `due`) instead of quizzing.

3. **Generation-first, one question at a time:**
   - Show ONLY the `Q:`. No hints, no partial answer.
   - **If the card has `self-explain: true`** in its frontmatter (or is
     tagged as such): explicitly ask for a full explanation in their own
     words first — "explicá esto con tus propias palabras, como si me lo
     tuvieras que enseñar a mí" — before grading, not just "answer the
     question." These are the densest derivation/threshold-concept cards;
     don't let a terse correct-sounding answer pass as equivalent to a full
     explanation.
   - Wait for the user's answer before revealing `A:`.

4. **Grade strictly** after they answer — correct / partial / incorrect.
   Partial = gets the gist but misses a specific detail or qualifier; don't
   round up to correct. Show the stored `A:` and a one-sentence explanation
   if they missed something. **For `self-explain` cards**, also point them
   to the card's `Ref:` line (topic-note section or source file) for the
   full derivation — the stored `A:` is intentionally terse, comparing
   against it alone isn't enough for these.

   **If the card is `self-explain: true` and was graded correct or
   partial** (only for the live `04-Quiz-Bank/karpathy/` deck — the frozen
   archive isn't tracked by quiron), that explanation is evidence you
   actually understand the concept, not just that you can answer it —
   record it:
   1. Write the explanation, paraphrased faithfully in your own words (not
      a verbatim transcript), to `05-Explanations/<card-filename-stem>.md`
      — create the file if it doesn't exist for this card, or append a new
      dated section if it does. No frontmatter required beyond a `date:`
      line — this is a raw record, not a `02-Topics/` note.
   2. Run:
      ```
      uv run --directory C:\SANTIAGO\quiron quiron evidence --add --vault <this vault> --card <card_path> --kind explained --ref 05-Explanations/<file>.md
      ```
   3. If it reports the card isn't mapped to any concept, don't treat it as
      an error — mention it in the round's closing summary and move on;
      the card's `Ref:` is presumably one of the already-known dangling
      ones from quiron's Fase 1. An incorrect answer produces no evidence
      at all — only correct/partial count as actually having explained it.

5. **Update scheduling** for that question's `srs:` line right after grading
   (SM-2 simplified), write it back into the file immediately:
   - Correct → `interval = round(interval * ease)`, `ease = min(3.0, ease + 0.1)`
   - Partial → `interval = max(1, round(interval * 0.5))`, ease unchanged
   - Incorrect → `interval = 1`, `ease = max(1.3, ease - 0.2)`, `lapses += 1`
   - `due = today + interval days`, `last_seen = today`

6. At the end: give a score, flag topics that need review (based on
   incorrect/partial answers), and show the next 1-2 upcoming `due` dates.

7. Update `last_tested` dates in the relevant quiz bank file frontmatter and
   note weak spots in the relevant `/02-Topics/` notes — same as before.

<!-- quiron:shared-quiz-me-evidence:start -->
## Native recall (managed by quiron — overrides any earlier step about Anki or `<!-- srs -->` comments)

Quiron schedules **concepts** with FSRS. Cards in the quiz bank are seed
material for a fresh question, never something to show. Do not read, write,
or reason about Anki or `<!-- srs: ... -->` comments.

Q = `quiron review`, vault = this vault's root.

1. Run `Q next --vault <vault> --n 5 --json` (add `--voice` when the user is
   talking). Empty list → say nothing is due and stop.
2. For each item, in order, one at a time:
   - Write ONE new question for the concept from its `seed_cards`, topic note
     (`notes_ref`) and `open_doubts`, shaped by `mode`:
     `recall` = state/define it · `why` = why is it true / why does it matter ·
     `apply` = small new problem or example · `explain` = explain it as to a
     beginner (Feynman). Don't reuse a seed card's wording.
   - Show only the question. No hints, no options, no seed answer. Wait.
   - After the answer, grade against the seed answer and the topic note:
     1 again = wrong or blank · 2 hard = gist but a key part missing or shaky ·
     3 good = correct with small gaps · 4 easy = correct, precise, fast.
     Then give the missing piece in 1–3 sentences.
   - Record it: `Q grade --vault <vault> --slug <slug> --rating <1-4>
     --mode <mode> --question "<question>" --answer "<their answer, short>"
     --operation-id <slug>-<YYYYMMDDHHMM> --json`.
     Rating 1 opens a doubt; 3–4 on `explain`/`apply` adds evidence — say so.
3. At the end: score per item, which concepts failed, next due dates.
   Never reveal answers before the user tries; never grade for them.
<!-- quiron:shared-quiz-me-evidence:end -->
