import os
from pathlib import Path


ENTRY = (
    "I dropped an unused column in Friday's 4:59 deploy, "
    "and by five its users were calling my mom."
)


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
