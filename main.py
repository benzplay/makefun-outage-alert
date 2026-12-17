#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, one
line: exactly three words of outage alert, then a brief
parenthetical reason. The alert itself is the flattest sentence
in on-call life, three words every engineer has typed with a
sinking stomach. The reason does the damage: a Friday deploy is
already a confession, and the twist is that it did not just break
production, it quietly promoted the users into the monitoring
team, the people who found the outage before any dashboard did.
Specific, believable, and painfully shareable mid-incident: the
joke needs no setup, because every on-call engineer has lived it.
Stdlib only, deterministic.
"""

import os

ENTRY = "Prod Is Down (Friday deploy promoted users to monitoring)"
assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.strip()
assert "\n" not in ENTRY
assert "http" not in ENTRY.lower()
_alert, _sep, _reason = ENTRY.partition(" (")
assert _sep and _reason.endswith(")"), ENTRY
assert len(_alert.split()) == 3, _alert
assert _reason[:-1].strip(), ENTRY


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
