---
description: Shared core for retrieval-practice quiz rounds
---

# /quiz-me — shared core

This is the part of `/quiz-me` already identical across every vault that has
one. It is a floor, not a full command: each vault's real command may include
this core plus its own extensions such as card file format, live Anki deck,
`self-explain`/Quiron evidence wiring, topic interleaving, empty-bank fallback,
or save-new-question steps. Those extensions are vault-specific by design.

---

1. For each `Q:`/`A:` pair, parse the trailing `<!-- srs: ease=X interval=Y due=YYYY-MM-DD lapses=Z last_seen=W -->` comment. No `srs:` line means never seen and due today.
2. Generation-first, one question at a time: show only the question, with no hints or partial answer. Wait for the user's answer before revealing the stored answer.
3. Grade strictly after they answer: correct, partial, or incorrect. Partial means they get the gist but miss a specific detail or qualifier. Show the stored answer and a one-sentence explanation if they missed something.
4. Update scheduling for that question's `srs:` line right after grading, write it back into the file immediately: correct means `interval = round(interval * ease)`, `ease = min(3.0, ease + 0.1)`; partial means `interval = max(1, round(interval * 0.5))`, ease unchanged; incorrect means `interval = 1`, `ease = max(1.3, ease - 0.2)`, `lapses += 1`; then set `due = today + interval days`, `last_seen = today`.
5. At the end: give a score, flag topics that need review based on incorrect/partial answers, and show the next one or two upcoming `due` dates.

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
