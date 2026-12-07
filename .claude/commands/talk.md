---
description: "Voice chat: record what I say, treat it as my message, reply out loud"
argument-hint: ""
---

# /talk

Voice chat. I talk, you answer.

Voice tools come from quiron's `quiron-voice` package: `qv-say`, `qv-answer` and `qv-server` must be on PATH (`uv tool install "quiron-voice[all] @ git+https://github.com/Santihs/quiron#subdirectory=packages/quiron-voice"`). The mic speech threshold is per machine: set `QUIRON_VOICE_THRESHOLD`, never edit it into this file. The first call starts a warm GPU daemon by itself; if a command fails with "not installed" or "did not start", tell me the error and stop. Do not try to install anything.


1. Record me right away: run `qv-answer --no-beep --silence 3` (English by default) with Bash (timeout 300000). Say nothing before recording.
2. Treat the TRANSCRIPT as my message. Whisper can mishear domain terms; resolve them from this vault's notes (02-Topics/*.md) before asking me.
3. Do what I asked, exactly as for a typed message (answer, explain, edit notes, run code).
4. Reply out loud with `qv-say --bg "..."` (English) as the LAST tool call: it returns at once and keeps speaking while my screen shows your text. Spoken reply: plain sentences, math said in words, no code or paths. On screen: file paths, code, tables, at most 3 keywords.
5. Language fallback: English is the default for both recording and speech. Switch to Spanish (`qv-answer --es`, `qv-say --es`) only when we don't understand each other: the transcript comes out garbled/empty-ish or doesn't make sense, or I ask for Spanish. In that case reply in Spanish for that turn and go back to English on the next `/talk` unless I say otherwise.
6. If I say "quiz me" / "repaso", switch to recall: run `quiron review next --vault <this vault> --n 1 --voice --json`, ask that one question out loud, record my next spoken answer with `quiron review grade ... --mode voice`, as in `/quiz-me`.
7. End the turn. I run `/talk` again to say the next thing; `qv-say --stop` silences you.

