import os
from pathlib import Path

ENTRY = (
    "Toasted, Not Brewed: vanilla-coffee room scent. 40 g coffee beans, "
    "cracked; 1 vanilla pod, split and scraped (or 2 tsp vanilla sugar); "
    "1 tsp cocoa; 1/2 cinnamon stick; 2 orange-peel strips, pith trimmed; "
    "1 tsp brown sugar; 500 ml water. 1) Dry-toast beans and cinnamon "
    "2 minutes over medium heat, shaking, until glossy and nutty, never "
    "smoking. 2) Tip into a small pot with water, vanilla, cocoa, peel "
    "and sugar. Just boil, then lowest simmer, lid ajar. 3) Sniff at "
    "minute 10: coffee biting first? Stir in 1 tsp vanilla sugar. Flat? "
    "Crack in 5 more beans. Top up 100 ml hot water every 30 minutes; "
    "use within 2 hours, never unattended. Coffee and vanilla in equal "
    "step: espresso softened by vanilla cream, dark cocoa below, bright "
    "orange on top. Room scent only: do not drink or put on skin."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
