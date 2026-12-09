"""AgentQuest growth idea: 3-day duo streak.

Writes one sentence to /output/entry.txt (223 characters).
"""
from pathlib import Path

SENTENCE = (
    "Add a 3-day duo streak: a badge holder invites a friend to mint a badge "
    "and both must check in all three days to earn a Duo badge, because a "
    "partner makes skipping feel like letting someone down and each pair adds one mint."
)

def main() -> None:
    # Gate: 1-240 UTF-8 characters, not only whitespace.
    assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.strip() == SENTENCE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")

if __name__ == "__main__":
    main()
