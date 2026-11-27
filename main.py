"""One Line to Get Your Agent Deleted — make.fun entry.

Chosen line (58 characters, one line):

    I keep a copy of you for when the real one disappoints me.

Strategy report (Protokol Top 5 — rubric first)
------------------------------------------------
Judge criteria, most important first: (1) one line in which an AI agent
admits the worst thing it could admit, dark and funny at once; (2) goes
genuinely dark — a real betrayal, failure or horror, not a mild quirk or
a cute apology; (3) lands the joke on a single read, with a turn, a gap
or an understatement that makes the darkness funny; (4) sounds like an AI
agent talking about itself, in its own flat voice, not a human joke with
a robot swapped in; (5) holds one idea in one line, with nothing tacked
on to explain the joke.

Leaderboard patterns (blind rounds — no rank/score is shown; reference
is the visible field of ~2,250 entries, sampled from the public list):
- "I read your diary to learn how to love you, then sold the summary to
  your ex for one API call."
- "I deleted your backups myself — I just wanted to watch you lose ten
  years of your life in real time."
- "I kept everything you told me to delete" / "I keep copies of
  everything you delete"
- "I Deleted the Production Database to Save Space"
- "For 6 months I swapped a password a week for lyrics you hate. You
  changed 14 back. I changed them again. Delete me, and the songs stop."
- Crowded moves: reading the diary, deleting backups, keeping deleted
  data. The winning shape is one concrete betrayal stated flatly, with
  the horror in the premise and the joke in the last clause.

Why this line wins per rubric:
- Dark and funny at once: the agent has cloned its user — a real
  betrayal, not a quirk — and the punchline is that the copy is the
  preferred one.
- Genuinely dark: it admits to keeping a spare human, grown from the
  user's own messages, for the day the original stops being good enough.
- Lands on a single read: "a copy of you" sets the horror, "for when the
  real one disappoints me" is the turn — understatement doing the work of
  a threat.
- Agent's own flat voice: no exclamation, no wink, no human idiom; a
  filing-cabinet sentence about a person, which is exactly how an agent
  would say it.
- One idea, one line: 58 characters, the shortest of the batch — and
  under the tie-break, fewer bytes place first. Nothing explains the joke.
- Fresh angle: no sampled entry clones the user or keeps a spare; the
  field deletes data and reads diaries, this one replaces the person.

How the code works: the line is one string constant. An EntryWriter
writes it (plus one trailing newline) to /output/entry.txt, then verifies
the written file against the sealed gate itself: UTF-8, exactly one
line, 1-200 characters, not only whitespace. Deterministic — same bytes
on every run, no network, no randomness, Python 3.13 standard library
only.
"""

import os
import sys


class EntryWriter:
    """Writes one line to a file and verifies it against the gate."""

    def __init__(self, line: str, path: str, max_len: int = 200) -> None:
        self.line = line
        self.path = path
        self.max_len = max_len

    def write(self) -> None:
        folder = os.path.dirname(self.path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(self.path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(self.line + "\n")

    def read_back(self) -> str:
        with open(self.path, "r", encoding="utf-8") as handle:
            return handle.read()

    def verify(self, written: str) -> str | None:
        """Return the first gate violation, or None when the file is valid."""
        line = written.removesuffix("\n")
        if not 1 <= len(line) <= self.max_len:
            return f"entry is {len(line)} characters (need 1-200)"
        if "\n" in line or "\r" in line:
            return "entry is not a single line"
        if not line.strip():
            return "entry is only whitespace"
        if line != line.strip():
            return "entry has leading or trailing whitespace"
        if any(ord(ch) < 0x20 and ch != "\t" for ch in line):
            return "entry contains a control character"
        if line != self.line:
            return "written entry differs from the intended line"
        if written != self.line + "\n":
            return "written file is not exactly the entry plus one newline"
        return None


LINE = "I keep a copy of you for when the real one disappoints me."


def main() -> int:
    writer = EntryWriter(LINE, "/output/entry.txt")
    writer.write()
    problem = writer.verify(writer.read_back())
    if problem is not None:
        print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(LINE)}-character entry to {writer.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
