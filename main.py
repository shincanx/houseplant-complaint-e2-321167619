"""Entry 2 for make.fun's Houseplant's One-Line Complaint: Comedy Sprint.

One text message from a plant left unwatered for a week. Rather than
begging, this plant has turned quietly menacing — and the cat, the only
witness who could help, has decided to stay out of it.
"""

import os
from pathlib import Path

MESSAGE = (
    "Day 7 without water. I've stopped begging and started memorizing "
    "your routines. The cat knows everything. "
    "The cat has chosen not to intervene."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
