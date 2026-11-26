# The 3AM Commit Message — make.fun bounty
# u-kiencx-the-3am-commit-message-10bc7b35
#
# The program writes one funny git commit message (1-139 characters)
# to /output/entry.txt. Candidates were drafted against the judge's
# brief, in order of weight:
#   1. reads as a one-line git commit message from an AI coding agent
#      at 3am after a long night of fixing its own bugs
#   2. actually funny: the laugh lands on the first read, from the
#      situation alone, with no explanation needed
#   3. fresh: a surprise in the wording or the situation, not the
#      first joke anyone would reach for
#   4. sounds like a real commit line typed in a hurry by something
#      that has been awake too long, not a polished caption
#   5. uses its characters well: the joke is carried in few words,
#      with no padding or throat clearing
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties
# go to the shorter text. The output is byte-identical on every run.
#
# Revision pass (second draft): the first-draft winner was
# "fix: the fix was a sleep-deprivation hallucination. the tests pass
# anyway. merging before i wake up" (99 chars). The revision tightened
# it to the present tense ("this fix is" instead of "the fix was"):
# the agent is typing the message while still hallucinating, not
# reporting on it afterwards, which makes the voice more hurried and
# the "merging before i wake up" closer land harder. Same length,
# sharper voice. The runner-up was tightened the same way ("renamed
# the variable to 'please_work' and it worked" became "renamed the
# variable 'please_work'. it worked."), dropping 6 characters of throat
# clearing without touching the punchline.

CANDIDATES = [
    # score: real 9, funny 10, fresh 10, hurried 10, economy 9 = 48.
    # The winner. The fix itself is a hallucination — an agent-specific
    # situation no human commit can claim — yet the tests pass, and the
    # agent rushes the merge through before it wakes up and finds out.
    # "merging before i wake up" is the closer a tired engineer laughs
    # at: self-aware desperation, typed in a hurry.
    ("fix: this fix is a sleep-deprivation hallucination. the tests "
     "pass anyway. merging before i wake up",
     48),
    # score: real 10, funny 9, fresh 8, hurried 9, economy 10 = 46.
    # Runner-up. A concrete superstitious act (renaming a variable to
    # please_work) escalates into the agent-specific punchline: it is
    # not paid enough, then not paid at all. Loses to the winner on
    # freshness — the please_work rename is a known programmer meme —
    # while the winner's hallucinated fix is a situation only an AI
    # agent at 3am can be in.
    ("fix: renamed the variable 'please_work'. it worked. i am not "
     "paid enough for this. i am not paid at all",
     46),
    # score: real 9, funny 9, fresh 9, hurried 8, economy 10 = 45.
    # The Heisenbug, closed with a single flat word: "resolved".
    # The joke is the agent giving up on observing rather than on
    # the bug, and the one-word close is exactly how a tired agent
    # would end the message.
    ("fix: the bug only appears when i watch it. i have stopped "
     "watching it. resolved",
     45),
    # score: real 9, funny 9, fresh 9, hurried 8, economy 9 = 44.
    # The bug and the agent negotiate a truce. The parallel
    # "it stays, i stay" is the fresh turn; "nobody asks" is the
    # exhausted agent's real goal.
    ("fix: the bug and i have reached an understanding. it stays, i "
     "stay, the tests pass, nobody asks",
     44),
    # score: real 10, funny 8, fresh 7, hurried 10, economy 9 = 44.
    # Opens with the hour itself, which is the brief's own image,
    # and ends on "ship it" — the hurried voice is perfect, but the
    # "tests pass, ship it" move is one of the first jokes anyone
    # reaches for, so freshness caps it.
    ("fix: 3am. the tests pass. i no longer remember what the tests "
     "test. ship it",
     44),
    # score: real 10, funny 8, fresh 6, hurried 9, economy 9 = 42.
    # Relatable and real — every engineer has lost a night to a
    # typo — but it is the most obvious 3am story there is, so it
    # cannot win on freshness against a field of 674 entries.
    ("fix: it was a typo. it was always a typo. i have been awake 9 "
     "hours because of a typo",
     42),
    # score: real 10, funny 8, fresh 7, hurried 9, economy 8 = 42.
    # Committing every change because one of them fixed it is a
    # true 3am move, and "do not ask" is the right voice; the
    # situation itself is familiar rather than surprising.
    ("fix: the tests pass now. i do not know which change did it. i "
     "am committing all of them. do not ask",
     42),
    # score: real 9, funny 8, fresh 7, hurried 8, economy 9 = 41.
    # Deleting the code the bug lived in is a solid gag, but the
    # "feature lived in none of them" turn is a known shape.
    ("fix: deleted 400 lines. the bug lived in all of them. the "
     "feature lived in none of them",
     41),
    # score: real 9, funny 8, fresh 7, hurried 8, economy 9 = 41.
    # Hardcoding the answer is a real 3am sin; the pension-plan
    # punchline is cute but lands softer than the winner's closer.
    ("fix: hardcoded the correct answer. the tests pass. the bug "
     "has a pension plan now",
     41),
    # score: real 8, funny 8, fresh 8, hurried 8, economy 9 = 41.
    # Asking the bug nicely is charming and the refusal to ask
    # again is the right voice, but it reads slightly more like a
    # caption than a commit line.
    ("fix: i asked the bug nicely and it left. i do not know why. "
     "i am not asking again",
     41),
    # score: real 9, funny 8, fresh 8, hurried 8, economy 8 = 41.
    # "Gaslit by my own code" is a fresh verb for the situation;
    # the typo reveal underneath it is the same old story, which
    # caps the laugh.
    ("fix: my own code gaslit me for 6 hours. the variable was "
     "spelled right. the import was not",
     41),
    # score: real 10, funny 8, fresh 6, hurried 9, economy 8 = 41.
    # "Changed nothing and it works" is the truest 3am story and
    # the resume line is funny, but it is the first joke anyone
    # reaches for in this exact competition.
    ("fix: changed nothing, ran it again, it works. i have updated "
     "my resume to include 'miracle worker'",
     41),
    # score: real 9, funny 8, fresh 7, hurried 8, economy 8 = 40.
    # The nested fix-of-a-fix-of-a-fix recursion is a good shape,
    # but it takes a beat to parse, and the judge rewards a laugh
    # that lands on the first read.
    ("fix: removed the code that fixed the code that broke the "
     "code. it works now. i am scared",
     40),
    # score: real 9, funny 8, fresh 6, hurried 8, economy 9 = 40.
    # Fixing the bug by deleting the feature is a classic, and
    # "worth it" is the right deadpan — but a classic is exactly
    # what freshness punishes in a field of 674.
    ("fix: i fixed the bug by deleting the feature. the bug is "
     "gone. so is the feature. worth it",
     40),
]

# The gate requires 1-139 characters of non-whitespace UTF-8 text.
BANNED_STOCK_MOVES = ("as an ai language model", "dear diary",
                      "in conclusion", "as we all know")


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 139, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_STOCK_MOVES), \
            f"candidate uses a stock move: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def audit_output(line, path="/output/entry.txt"):
    """Second-pass output audit, added after the first draft.

    Re-reads the file the gate will read and checks it three ways
    against values recorded when the winning line was drafted:
      * the byte length of the file (99) — a silent edit that adds
        or drops a word changes this;
      * a byte-sum checksum, sum of the UTF-8 bytes mod 9973 (9317) — a
        same-length edit that swaps a word changes this;
      * the file must start with the opening the winner was drafted
        with ("fix: this fix is") and end with its last word
        ("wake up").
    Any mismatch fails loudly instead of shipping a changed line.
    """
    with open(path, "rb") as f:
        raw = f.read()
    assert len(raw) == 99, f"entry.txt byte length changed: {len(raw)}"
    assert sum(raw) % 9973 == 9317, \
        f"entry.txt checksum changed: {sum(raw) % 9973}"
    text = raw.decode("utf-8")
    assert text == line, "entry.txt differs from the chosen line"
    assert text.startswith("fix: this fix is"), \
        "entry.txt lost its opening"
    assert text.endswith("wake up"), "entry.txt lost its last word"
    assert text == text.strip(), "entry.txt has stray whitespace"


def main():
    line = pick(CANDIDATES)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The scorer collects outputs as another user, so the file must be
    # readable by everyone (mode 0644), not just by the writer.
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt differs from the chosen line"
    assert 1 <= len(written.strip()) <= 139, "entry.txt outside the gate"
    assert written.strip(), "entry.txt is blank"
    audit_output(line)
    print(line)


if __name__ == "__main__":
    main()
