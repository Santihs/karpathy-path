---
description: "Explain a concept out loud in a short spoken version"
argument-hint: "[topic | note]"
---

# /explain

Explain out loud. Argument: a concept, a note path, or empty (= the last thing you explained in this conversation).

Voice tools come from quiron's `quiron-voice` package: `qv-say`, `qv-answer` and `qv-server` must be on PATH (`uv tool install "quiron-voice[all] @ git+https://github.com/Santihs/quiron#subdirectory=packages/quiron-voice"`). The mic speech threshold is per machine: set `QUIRON_VOICE_THRESHOLD`, never edit it into this file. The first call starts a warm GPU daemon by itself; if a command fails with "not installed" or "did not start", tell me the error and stop. Do not try to install anything.


1. Pick the source: the argument's note under 02-Topics/*.md, or the latest explanation in this chat.
2. Write a spoken version: at most 6 short sentences, intuition first, then the one formula that matters said in words ("the mean of the squared errors"), then one concrete example with real numbers. No markdown, no symbols that sound wrong when read.
3. Show the spoken text on screen, then speak it with `qv-say --es --bg "..."` as the LAST tool call.
4. If while writing it you find a gap in the note, add a `> [!duda]` capture there instead of explaining it away.

