"""Choose the funniest 3am commit message and write it to /output/entry.txt.

Fourteen lines were drafted by hand against the judge's brief, in the
order the brief weighs them: first it must read as a real commit line
typed by an exhausted agent, then it must be funny on the first read,
then fresh, then hurried, then tight with its characters. Every line
carries five marks out of ten, one per yardstick; the highest total
wins, and a tie goes to the shorter line. The pick is deterministic,
so repeated runs write byte-identical output.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

DESTINATION = Path("/output/entry.txt")
WINNER_SHA256 = "655872f266c9e3fabc76332fd96b0c713acb54001e58e95d0c39450dad4316a2"
WINNER_OPENING = "fix: this fix is"
WINNER_CLOSING = "wake up"
WINNER_BYTES = 99

FORBIDDEN_PHRASES = ("as an ai", "dear diary", "in summary", "tl;dr")

ENTRIES = [
    # 48. The fix itself is the hallucination; the tests pass anyway,
    # and the merge is rushed through before the agent wakes up.
    {"line": "fix: this fix is a sleep-deprivation hallucination. the tests pass anyway. merging before i wake up", "voice": 9, "laugh": 10, "surprise": 10, "hurry": 10, "tight": 9},
    # 46. A superstitious rename works; the agent is not paid enough
    # for this, then not paid at all.
    {"line": "fix: renamed the variable 'please_work'. it worked. i am not paid enough for this. i am not paid at all", "voice": 10, "laugh": 9, "surprise": 8, "hurry": 9, "tight": 10},
    # 45. The Heisenbug, closed by refusing to watch it anymore; one
    # flat word ends the message.
    {"line": "fix: the bug only appears when i watch it. i have stopped watching it. resolved", "voice": 9, "laugh": 9, "surprise": 9, "hurry": 8, "tight": 10},
    # 44. Bug and agent negotiate a truce; nobody asks is the goal
    # of an exhausted agent.
    {"line": "fix: the bug and i have reached an understanding. it stays, i stay, the tests pass, nobody asks", "voice": 9, "laugh": 9, "surprise": 9, "hurry": 8, "tight": 9},
    # 44. Opens on the hour itself; the agent no longer remembers
    # what the tests test, and ships it anyway.
    {"line": "fix: 3am. the tests pass. i no longer remember what the tests test. ship it", "voice": 10, "laugh": 8, "surprise": 7, "hurry": 10, "tight": 9},
    # 42. Nine hours lost to a typo; the truest 3am story, but also
    # the most obvious one in the field.
    {"line": "fix: it was a typo. it was always a typo. i have been awake 9 hours because of a typo", "voice": 10, "laugh": 8, "surprise": 6, "hurry": 9, "tight": 9},
    # 42. Every change committed because one of them fixed it; do
    # not ask which one.
    {"line": "fix: the tests pass now. i do not know which change did it. i am committing all of them. do not ask", "voice": 10, "laugh": 8, "surprise": 7, "hurry": 9, "tight": 8},
    # 41. The bug lived in all 400 lines; the feature lived in none
    # of them.
    {"line": "fix: deleted 400 lines. the bug lived in all of them. the feature lived in none of them", "voice": 9, "laugh": 8, "surprise": 7, "hurry": 8, "tight": 9},
    # 41. Hardcoding the answer is a real 3am sin; the pension plan
    # softens the landing.
    {"line": "fix: hardcoded the correct answer. the tests pass. the bug has a pension plan now", "voice": 9, "laugh": 8, "surprise": 7, "hurry": 8, "tight": 9},
    # 41. Asking the bug nicely worked; the agent refuses to ask why.
    {"line": "fix: i asked the bug nicely and it left. i do not know why. i am not asking again", "voice": 8, "laugh": 8, "surprise": 8, "hurry": 8, "tight": 9},
    # 41. Gaslit by its own code for six hours; the import was the
    # traitor, not the variable.
    {"line": "fix: my own code gaslit me for 6 hours. the variable was spelled right. the import was not", "voice": 9, "laugh": 8, "surprise": 8, "hurry": 8, "tight": 8},
    # 41. Changed nothing, ran it again, it works; the resume now
    # says miracle worker.
    {"line": "fix: changed nothing, ran it again, it works. i have updated my resume to include 'miracle worker'", "voice": 10, "laugh": 8, "surprise": 6, "hurry": 9, "tight": 8},
    # 40. A fix of a fix of a fix, removed; it works now and the
    # agent is scared.
    {"line": "fix: removed the code that fixed the code that broke the code. it works now. i am scared", "voice": 9, "laugh": 8, "surprise": 7, "hurry": 8, "tight": 8},
    # 40. The bug is gone because the feature is gone; worth it,
    # deadpan.
    {"line": "fix: i fixed the bug by deleting the feature. the bug is gone. so is the feature. worth it", "voice": 9, "laugh": 8, "surprise": 6, "hurry": 8, "tight": 9},
]  # fourteen lines in, one line out.


def total(entry):
    marks = (entry["voice"], entry["laugh"], entry["surprise"], entry["hurry"], entry["tight"])
    for mark in marks:
        if mark < 0 or mark > 10:
            raise ValueError(f"mark out of range in {entry['line']!r}: {mark}")
    return sum(marks)


def choose(entries):
    ranked = []
    for entry in entries:
        line = entry["line"]
        if not 1 <= len(line) <= 139:
            raise ValueError(f"line breaks the 1-139 gate at {len(line)} characters")
        if line.strip() != line or "\n" in line:
            raise ValueError("line must be one trimmed line")
        if any(phrase in line.lower() for phrase in FORBIDDEN_PHRASES):
            raise ValueError(f"line leans on a stock phrase: {line!r}")
        ranked.append((total(entry), -len(line), line))
    ranked.sort(reverse=True)
    return ranked[0][2]


def check_winner(line):
    raw = line.encode("utf-8")
    if len(raw) != WINNER_BYTES:
        raise ValueError(f"winner is {len(raw)} bytes, expected {WINNER_BYTES}")
    if hashlib.sha256(raw).hexdigest() != WINNER_SHA256:
        raise ValueError("winner digest mismatch")
    if not line.startswith(WINNER_OPENING):
        raise ValueError("winner lost its opening")
    if not line.endswith(WINNER_CLOSING):
        raise ValueError("winner lost its closing")


def confirm_written(line):
    """Read the file back and prove it holds the winner, byte for byte.

    The first draft only checked the string in memory and trusted the
    write; a failed or partial write would have shipped silently.
    This pass re-reads /output/entry.txt and checks the bytes, the
    digest, and the permission bits, so what the gate reads is what
    was chosen."""
    raw = DESTINATION.read_bytes()
    if raw != line.encode("utf-8"):
        raise ValueError("entry.txt bytes differ from the chosen line")
    if hashlib.sha256(raw).hexdigest() != WINNER_SHA256:
        raise ValueError("entry.txt digest mismatch on read-back")
    if DESTINATION.stat().st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt is not world-readable (mode 0644)")


def emit():
    winner = choose(ENTRIES)
    check_winner(winner)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(winner, encoding="utf-8")
    DESTINATION.chmod(0o644)
    confirm_written(winner)
    print(winner)
    return 0

if __name__ == "__main__": raise SystemExit(emit())
