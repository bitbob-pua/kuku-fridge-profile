# SPDX-License-Identifier: MIT
import os, sys
from pathlib import Path
ENTRY = "Emotionally available, cooks twice a year, owns three mustards and a mystery Tupperware from March — looking for someone brave enough to throw it out with me."
def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
if __name__ == "__main__":
    main()
