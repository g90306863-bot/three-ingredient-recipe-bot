import os
from pathlib import Path


LINE = (
    "Pasta, peas, Parmesan: mash half the peas with Parmesan and a splash of starchy pasta water; "
    "toss hot pasta off heat until glossy, sweet, salty, silky."
)


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    _ = input_dir

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
