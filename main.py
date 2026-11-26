"""The Dog Reviews the Mailman — entry program v1.

Writes exactly one line (a funny one-line dog review of the mailman)
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Deterministic: no randomness, no network, no external dependencies.
No writes to dirname(__file__) or CWD.

Angle (v1): failed bribe. The dog offers its highest-value tribute
(best stick + finest sock); the mailman repays it with a bill and
the smell of seven other dogs. Twist / punchline at the end:
"Traitor. Zero bones." — a dog-scale rating, not a human star rating.
Deliberately avoids the existing competitor angle (five-star review +
barking through the fence + slobber tip).
"""

import os

ENTRY = (
    "I offered him my best stick and my finest sock as tribute, "
    "and he repaid me with a bill and the smell of seven other dogs. "
    "Traitor. Zero bones."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
