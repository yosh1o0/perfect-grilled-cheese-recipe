"""One-line recipe for the perfect grilled cheese sandwich.

Draft candidates:
1. Butter good bread, add lots of cheese, and grill it slowly until
   golden and melted all the way through.
2. Mayo the outside of sourdough, fill with cheddar and mozzarella,
   and grill on low until crisp outside and molten inside.
3. The perfect grilled cheese is crunchy, gooey, salty and golden,
   with cheese pulling in long strings from every bite.

Candidate 1 never says which bread or cheese; candidate 3 only
describes the result. Candidate 2 names the bread, the blend and the
fat on the crust, so it is the one worth keeping.

Revision: candidate 2 had no timing and no trick, so the final line
grates the cheese and piles it to the very edges (it fries into a lacy
rim), fixes the heat at low for 3 minutes a side, and rests the
sandwich 1 minute on a rack so steam cannot soften the crust.
"""

import os
from pathlib import Path

LINE = (
    "Mayo both outer sides of thick sourdough, pile grated sharp "
    "cheddar and mozzarella to the edges, grill on low 3 minutes a "
    "side till deep gold and lacy at the rim, then rest 1 minute on a rack."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
