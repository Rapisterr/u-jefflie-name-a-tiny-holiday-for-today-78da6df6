import os
from pathlib import Path

HOLIDAY = (
    "Museum of Almosts: Label one unfinished thing "
    "and admire it for a full minute."
)


def main():
    assert 1 <= len(HOLIDAY) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(HOLIDAY, encoding="utf-8")
    print(HOLIDAY)


if __name__ == "__main__":
    main()
