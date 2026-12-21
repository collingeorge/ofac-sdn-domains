#!/usr/bin/env python3
"""Extract the website identifiers from OFAC's SDN.XML into a plain text file.

Usage: extract.py SDN.XML sdn-websites.txt

The values are written exactly as they appear in SDN.XML, one per line, sorted.
The script stops without writing if the input does not look like a full SDN file.
"""
import datetime
import re
import sys

SOURCE = "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN.XML"
MIN_RECORDS = 10000
MIN_WEBSITES = 500


def main() -> None:
    src, out = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8", errors="replace") as f:
        xml = f.read()

    published = re.search(r"<Publish_Date>([^<]+)</Publish_Date>", xml)
    if not published:
        sys.exit("STOP: no Publish_Date in the file. Nothing written.")
    record_count = re.search(r"<Record_Count>(\d+)</Record_Count>", xml)
    records = int(record_count.group(1)) if record_count else 0
    if records < MIN_RECORDS:
        sys.exit(f"STOP: record count {records} is below {MIN_RECORDS}. Nothing written.")
    if "</sdnList>" not in xml:
        sys.exit("STOP: the file is cut short (no closing sdnList tag). Nothing written.")

    found = re.findall(r"<idType>Website</idType>\s*<idNumber>([^<]*)</idNumber>", xml)
    values = sorted({v.strip() for v in found if v.strip() and "\n" not in v.strip()})
    if len(values) < MIN_WEBSITES:
        sys.exit(f"STOP: only {len(values)} website identifiers found, expected at least {MIN_WEBSITES}. Nothing written.")

    checked = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("# OFAC SDN website identifiers, one per line, as written in SDN.XML\n")
        f.write(f"# source: {SOURCE}\n")
        f.write(f"# publish_date: {published.group(1).strip()}\n")
        f.write(f"# records: {records}\n")
        f.write(f"# count: {len(values)}\n")
        f.write(f"# checked: {checked}\n")
        for v in values:
            f.write(v + "\n")
    print(f"published {published.group(1).strip()}, records {records}, website identifiers {len(values)}, checked {checked}")


if __name__ == "__main__":
    main()
