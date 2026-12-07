---
description: "Voice drill: ask out loud, record my answer, grade it"
argument-hint: "[topic | note]"
---

# /drill

Voice drill: you ask out loud, I answer out loud, you grade. Argument: a topic, `weak` (lowest-confidence concepts from `quiron today`), or empty (cards due or most recent topic).

Voice tools come from quiron's `quiron-voice` package: `qv-say`, `qv-answer` and `qv-server` must be on PATH (`uv tool install "quiron-voice[all] @ git+https://github.com/Santihs/quiron#subdirectory=packages/quiron-voice"`). The mic speech threshold is per machine: set `QUIRON_VOICE_THRESHOLD`, never edit it into this file. The first call starts a warm GPU daemon by itself; if a command fails with "not installed" or "did not start", tell me the error and stop. Do not try to install anything.


One question per turn:
1. Pick one question from the deck (04-Quiz-Bank/karpathy/*.md) or write one from 02-Topics/*.md for the chosen topic. Show only the question on screen.
2. Ask it: `qv-say --es "<question>"` (foreground, so recording starts after you finish speaking).
3. Record my answer yourself: `qv-answer --es --target 60` with Bash (timeout 300000). Never ask me to run it.
4. Grade against the card answer / note: correct (1-5), explains why (1-5), connects to another concept (1-5); add pacing notes only if wpm, pauses or fillers stand out.
5. Speak feedback with `qv-say --es --bg` (max 3 sentences: what was right, the gap, the better phrasing) as the LAST tool call. On screen: score line + the better phrasing.
6. Record evidence the same way /quiz-me does for this vault (`quiron evidence --add`) when the question maps to a concept.
7. End the turn. `/drill` continues; `/drill again` repeats the question. When I say stop, give a 3-sentence summary and add it to today's daily log.

