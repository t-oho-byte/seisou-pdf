"""Extract explicit area and annual frequency pairs from text PDFs."""
import argparse
import csv
from pathlib import Path
import re
import unicodedata

import pdfplumber


AREA = (r"(?P<area>(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?)"
        r"\s*(?:m2|m\^2|平米|平方メートル)")
YEAR = r"(?:年間?\s*(?P<n>[0-9]+)\s*回|(?P<m>[0-9]+)\s*回\s*/\s*年)"
FORMATS = [re.compile(a + r"\s+" + b, re.I) for a, b in [(AREA, YEAR), (YEAR, AREA)]]
DIGITS = str.maketrans("０１２３４５６７８９，．", "0123456789,.")


def parse(line):
    """Return a label, area and annual count, or None for unrecognized lines."""
    for gap in re.finditer(r"\s+", line.strip()):
        label = line.strip()[:gap.start()]
        suffix = line.strip()[gap.end():].translate(DIGITS)
        suffix = suffix.replace("㎡", "m2").replace("²", "2").replace("ｍ", "m").replace("／", "/")
        for pattern in FORMATS:
            match = pattern.fullmatch(suffix)
            if match:
                area = match["area"].replace(",", "")
                count = match["n"] or match["m"]
                return label, area, count
    return None


def csv_label(label):
    """Prefix spreadsheet formula markers with an apostrophe."""
    if unicodedata.normalize("NFKC", label).lstrip().startswith(("=", "+", "-", "@")):
        return "'" + label
    return label


def extract(source, target):
    """Write candidate rows. Page and text line numbers are one-based."""
    rows = []
    blank_pages = []
    with pdfplumber.open(source) as doc:
        for page_no, page in enumerate(doc.pages, 1):
            text = page.extract_text() or ""
            if not text.strip():
                blank_pages.append(page_no)
            for line_no, line in enumerate(text.splitlines(), 1):
                item = parse(line)
                if item:
                    label, area, count = item
                    rows.append((page_no, line_no, csv_label(label), area, count))
            page.close()
    with Path(target).open("x", encoding="utf-8-sig", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["page", "line", "label", "area_m2", "times_per_year"])
        writer.writerows(rows)
    return len(rows), blank_pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("csv", type=Path, help="New CSV file")
    args = parser.parse_args()
    try:
        count, blank = extract(args.pdf, args.csv)
    except OSError as error:
        parser.error(str(error))
    print(f"Candidates: {count}. Verify every page against the PDF.")
    if blank:
        print("Pages without extractable text:", *blank)


if __name__ == "__main__":
    main()
