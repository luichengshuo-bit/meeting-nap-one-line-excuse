"""Write the meeting-nap one-line excuse to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = "Sorry, my eyes were in power-saving mode till you said my name."


def main() -> None:
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
