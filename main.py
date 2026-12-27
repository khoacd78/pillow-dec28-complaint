from pathlib import Path

LINE = (
    "You fold me in half for your 3 a.m. doomscroll, punch me for having a crease, "
    "then demote me to knee duty by dawn."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
