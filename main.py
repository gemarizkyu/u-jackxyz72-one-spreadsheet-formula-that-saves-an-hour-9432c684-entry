#!/usr/bin/env python3
"""Write one reusable Google Sheets formula that saves an hour."""

from pathlib import Path

TEXT = """Google Sheets — paste in E1 (leave E:G empty; it spills):
=QUERY(A2:C,"select A,sum(C),count(B) where A<>'' group by A order by sum(C) desc label A 'Product',sum(C) 'Total',count(B) 'Orders'",0)
When: month-end sales rollup — replaces building a pivot or a SUMIF per product and re-sorting; append new rows in A:C and totals/orders re-rank themselves.
Example A:C (Product|Invoice|Amount):
Tea|INV-1|120
Coffee|INV-2|95
Tea|INV-3|80
Cake|INV-4|50
Coffee|INV-5|110
Result spills E:G:
Product|Total|Orders
Coffee|205|2
Tea|200|2
Cake|50|1
Check: #VALUE!/wrong total = Amount stored as text (left-aligned): Format>Number or retype; never type $ in cells. 'Tea' vs 'tea ' = separate groups: standardise names (find/replace; TRIM the source). Header wrong = range starts A2, headers in row 1, trailing 0 = no header rows inside range. #REF! = E:G not empty: clear the spill area. Blank Product rows are filtered by where A<>''; blank Amount still counts the order but adds 0: fill it or delete the row."""


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, len(text)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
