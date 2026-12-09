"""Write the deterministic AgentQuest growth idea."""

import os
from pathlib import Path


SENTENCE = (
    "After the first check-in, pin a badge preview with two empty slots to the "
    "user's profile; the next two daily check-ins fill them and unlock minting, "
    "giving users a visible goal to complete."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(SENTENCE.encode("utf-8"))


if __name__ == "__main__":
    main()
