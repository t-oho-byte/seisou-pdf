# seisou-pdf

[日本語](README.md) · [MIT](LICENSE)

Extract candidate areas and annual frequencies from Japanese cleaning specifications into a CSV file. Processing runs locally.

**Totals and repeated labels are included.** Summing rows can double-count areas. Check each page, heading and footnote against the original.

[Format guide and public document examples (Japanese)](GUIDE.md) · [Download ZIP](https://github.com/t-oho-byte/seisou-pdf/archive/refs/heads/main.zip)

## Preview without installing

[Open the fictional PDF](examples/sample.pdf) → [Inspect all five CSV rows](examples/sample.csv)

On page one, 東館① 床洗浄 covers 1200.5 m² twice a year. The total (合計) on page two is extracted too. Use the page and line columns to check the source.

[Report an extraction issue using a fictional example](https://github.com/t-oho-byte/seisou-pdf/issues/new?template=extraction.md)

## Quick start

Python 3.10 or later, macOS or Linux. Run from the extracted directory. Installing dependencies requires network access.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
seisou-pdf examples/sample.pdf output.csv
python -m unittest -v
```

The fictional two-page sample produces five candidates. Choose a new output filename each time.

| page | line | label | area_m2 | times_per_year |
|---|---|---|---|---|
| 1 | 3 | 東館① 床洗浄 | 1200.5 | 2 |
| 1 | 4 | 西館 ガラス清掃 | 45.8 | 6 |

Page and extracted line numbers start at one. The line number resets on each page.

## Scope

Each row must contain a label followed by an area and an annual frequency in either order, separated by whitespace. Examples include 東館 床洗浄 120㎡ 年2回 and 西館 年6回 45.8m². No OCR, table reconstruction, aggregation or monthly or weekly conversions. Images and wrapped lines may be missed, and values from different columns may be paired incorrectly.

Use trusted PDFs only. Report issues with synthetic examples and expected results. Keep customer documents and real output files private.
