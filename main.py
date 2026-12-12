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


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
