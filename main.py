"""The Resolution I Already Broke: One Funny Line.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class ResolutionLine:
    """Assemble the confession from its two beats."""

    LIMIT = 160

    def __init__(self):
        self.setup = "My resolution was no sugar in January."
        self.punchline = (
            "I broke it at 12:04 a.m. eating the emergency cake "
            "I had hidden from myself in November."
        )

    def render(self):
        line = f"{self.setup} {self.punchline}"
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ResolutionLine().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
