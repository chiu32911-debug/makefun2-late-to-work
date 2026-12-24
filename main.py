"""Write the entry line to /output/entry.txt (and print it). Stdlib only."""

from pathlib import Path

# The one-line entry, exactly as the house judge reads it.
ENTRY = "Sorry I'm late - my alarm clock unionized overnight and negotiated a later start."


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
