"""Write one original line about everyday life with an AI assistant.

The make.fun harness (program/v1) runs this program in a sandbox with
no network and reads the result from /output/entry.txt. The line is
fixed and deterministic: the same 131 characters on every run.
"""

# Revision: guest-bathroom toothbrush premise — the apology landed, the toothbrush moved.
from pathlib import Path

LINE = (
    "My assistant softened my apology to Maya; she replied "
    "'Thank you for reaching out.' Her toothbrush now lives "
    "in the guest bathroom."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
