"""Phone Dies at 1%: a one-line joke entry.

Construction: the joke stages the universally recognised last-percent
plea as a negotiation. The offers escalate from the practical (a
charger) to the absurdly sincere (a better life), and the payoff
reveals what all that bargaining was really for — one last text.
Warm and self-recognising rather than mocking, it lands in a single
breath well under the 140-character limit.
"""

import os
from pathlib import Path

JOKE = (
    "At 1% I promised my phone a charger, a new case, a better life "
    "— anything for one last text."
)


def output_path() -> Path:
    """Return where the entry goes.

    Defaults to /output/entry.txt as the gate requires. The
    ENTRY_OUTPUT environment variable may override it, which makes
    local testing possible without touching /output.
    """
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def check_gate(line: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject.

    The sealed scorer accepts 1 to 140 characters of UTF-8 on one
    line, not only whitespace; the joke above is 92 characters.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-blank line")


def main() -> None:
    check_gate(JOKE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
