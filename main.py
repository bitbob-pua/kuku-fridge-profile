# SPDX-License-Identifier: MIT
# The fridge's dating profile sells emotional availability plus three mustards.
# A mystery Tupperware dating from March is the brave-partner test at the end.
import os
import sys
from pathlib import Path

# Breaking before the em dash keeps the profile's hopeful ask on its own line.
ENTRY = (
    "Emotionally available, cooks twice a year, owns three mustards "
    "and a mystery Tupperware from March — looking for someone brave enough to throw it out with me."
)

# A supplied argv destination is used verbatim for quick local checks.
# Failing that, MAKEFUN_OUTPUT_DIR redirects the profile away from /output.
def main() -> None:
    # Creating the parent folder first means a fresh output directory just works.
    if len(sys.argv) > 1:
        fridge_path = Path(sys.argv[1])
    else:
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        fridge_path = output_dir / "entry.txt"
    fridge_path.parent.mkdir(parents=True, exist_ok=True)
    fridge_path.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
