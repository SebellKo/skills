"""Package canonical planning templates into installable skill assets."""
from pathlib import Path
import argparse
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    pairs = [(root / "templates" / name, root / "skills/plan-project/assets/templates" / name)
             for name in ("PRD_TEMPLATE.md", "SPEC_TEMPLATE.md", "STORY_TEMPLATE.md")]
    pairs += [(root / "planning/PLANNING_GUIDE.md", root / "skills/plan-project/assets/planning/PLANNING_GUIDE.md"),
              (root / "templates/DECISION_TEMPLATE.md", root / "skills/check-feasibility/assets/templates/DECISION_TEMPLATE.md")]
    mismatches = []
    for source, target in pairs:
        if args.check:
            if not target.exists() or target.read_bytes() != source.read_bytes():
                mismatches.append(str(target.relative_to(root)))
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    if mismatches:
        parser.exit(1, "Out of sync: " + ", ".join(mismatches) + "\n")
    print("Planning templates match" if args.check else "Planning templates synchronized")


if __name__ == "__main__":
    main()
