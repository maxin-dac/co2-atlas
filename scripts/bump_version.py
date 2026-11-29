
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from co2_atlas import versioning 

REPO = Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> None:
    
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("level", choices=versioning.DEFAULT_MESSAGES.keys(),
                        help="niveau d'incrémentation (major / minor / patch)")
    parser.add_argument("--message", default=None,
                        help="libellé de l'entrée CHANGELOG (défaut selon le niveau)")
    args = parser.parse_args(argv)

    current = versioning.read_version(REPO)
    new = versioning.bump(current, args.level)
    message = args.message or versioning.DEFAULT_MESSAGES[args.level]

    versioning.write_version(REPO, new)
    versioning.prepend_changelog(REPO, new, date.today(), message)
    print(new)


if __name__ == "__main__":
    main()
