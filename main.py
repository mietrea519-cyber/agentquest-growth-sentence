"""One sentence to grow AgentQuest.

Writes a single growth idea to /output/entry.txt: linked check-ins mint a
duo badge only when both friends check in on the same day.
"""

import os

SENTENCE = (
    "Let two friends link their check-ins so both mint a duo badge only "
    "when both check in on the same day, turning one daily habit into two "
    "daily mints."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit("sentence outside the 1-240 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
