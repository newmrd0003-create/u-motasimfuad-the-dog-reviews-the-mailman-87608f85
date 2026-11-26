"""The Dog Reviews the Mailman — entry program v2.

Writes exactly one line (a funny one-line dog review of the mailman)
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Deterministic: no randomness, no network, no external dependencies.
No writes to dirname(__file__) or CWD.

v2: validate the entry before writing and verify the written file
afterwards (content + sha256) so a corrupt or truncated write fails
loudly instead of shipping silently.

Angle (v1): failed bribe. The dog offers its highest-value tribute
(best stick + finest sock); the mailman repays it with a bill and
the smell of seven other dogs. Twist / punchline at the end:
"Traitor. Zero bones." — a dog-scale rating, not a human star rating.
Deliberately avoids the existing competitor angle (five-star review +
barking through the fence + slobber tip).
"""

import hashlib
import os

ENTRY = (
    "I offered him my best stick and my finest sock as tribute, "
    "and he repaid me with a bill and the smell of seven other dogs. "
    "Traitor. Zero bones."
)


def validate(entry: str) -> tuple[bool, list[str]]:
    """Check the entry is exactly one non-empty line, 1-200 chars."""
    errors: list[str] = []
    if not entry.strip():
        errors.append("entry is empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        errors.append("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        errors.append(f"entry length {len(entry)} outside 1-200 chars")
    return (not errors, errors)


def main() -> None:
    ok, errors = validate(ENTRY)
    if not ok:
        raise SystemExit("invalid entry: " + "; ".join(errors))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Write-verify: read back and compare content + sha256.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise SystemExit(1)
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    expected = hashlib.sha256((ENTRY + "\n").encode("utf-8")).hexdigest()
    if digest != expected:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
