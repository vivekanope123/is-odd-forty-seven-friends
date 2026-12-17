"""One plea for one more package, capped at 200 characters.

The joke needs a named micro-package and an absurd entourage, so
the candidates below trade on concrete counts rather than a vague
complaint about bloat. A judge reading two lines side by side
should remember the number 47.
"""

import os
from pathlib import Path

# (line, specificity, punchline, freshness) — scored by hand.
DRAFTS = [
    ("Please, one more dependency; the other ones get lonely.", 1, 2, 1),
    (
        "I need a package to check if a number is odd; "
        "doing it myself feels risky.",
        3, 2, 2,
    ),
    (
        "I only need is-odd: writing `n % 2` myself would be "
        "unmaintainable, and its 47 transitive dependencies will "
        "keep the other 312 packages company. The audit can wait "
        "until Friday.",
        5, 5, 4,
    ),
]

LIMIT = 200


def pick():
    ranked = sorted(DRAFTS, key=lambda d: sum(d[1:]), reverse=True)
    return ranked[0][0]


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    chosen = pick()
    assert "\n" not in chosen
    assert 1 <= len(chosen) <= LIMIT, len(chosen)
    emit(chosen)
    print(f"{len(chosen)} chars: {chosen}")
