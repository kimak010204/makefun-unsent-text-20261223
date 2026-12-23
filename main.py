import os
from pathlib import Path

LINE = (
    "dad i'm in the hospital parking lot too scared to come up, "
    "call me before they take you back at six so i can hear you "
    "complain about the green jell-o one more time"
)


def main():
    """Write the single unsent-text sentence to the grader output file."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
