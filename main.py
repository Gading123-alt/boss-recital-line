import os
from pathlib import Path

ENTRY = (
    "Per your 11:48 p.m. ping: thanks for presenting my churn model as "
    "yours at 9:00; I missed my daughter's only recital building it, so "
    "please enjoy the bonus—she already knows your name."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
