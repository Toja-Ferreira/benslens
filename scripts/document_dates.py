"""Write data/document_dates.json: when each PDF says it was last changed, so the app can flag old ones.

Usage:  python scripts/document_dates.py       needs the PDFs (make download)
It is the date inside the file, not one printed on the page: a sheet saved again later looks newer than it is.
A file without a date is left out.
"""

import json
import sys

import yaml

from collect import document_date
from labelling import AUTOMATIC, ROOT, pdf_path, sources

OUT = ROOT / "data" / "document_dates.json"


def main() -> int:
    ids = [*sources(), *(e["id"] for e in yaml.safe_load(AUTOMATIC.read_text(encoding="utf-8")))]
    dates = {i: d for i in ids if (d := document_date(pdf_path(i)))}
    OUT.write_text(json.dumps(dates, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(dates)} dates, {len(ids) - len(dates)} files without one: {sorted(set(ids) - set(dates))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
