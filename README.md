# OFAC SDN website identifiers

A daily mirror of the website identifiers in the Specially Designated Nationals (SDN) list published by the U.S. Treasury's Office of Foreign Assets Control (OFAC).

## What is here

- `sdn-websites.txt`: every `Website` identifier in OFAC's `SDN.XML`, one per line, sorted, written exactly as OFAC publishes it. Lines that start with `#` are a header: the source address, OFAC's publish date, the record count, the number of identifiers, and the date the file was last checked.
- `extract.py`: the script that builds the file.
- `.github/workflows/update.yml`: the GitHub Action that runs the script every day at 23:30 UTC.

## How it works

1. The Action downloads `SDN.XML` from OFAC's Sanctions List Service.
2. It stops without changing anything if the file looks incomplete: no publish date, fewer than 10,000 records, no closing tag, or fewer than 500 website identifiers.
3. It writes `sdn-websites.txt` and commits it. The `checked` date changes every day, so a commit each day shows the mirror is running.

## Limits

- The values are not cleaned. Some are full addresses with a path, and some are pages on shared platforms. Anything that uses the file should clean the values and decide what to do with shared platforms.
- This is a copy. OFAC's own list is the authority: <https://ofac.treasury.gov/sanctions-list-service>.
- The file can be up to a day behind OFAC.
- This repository is not affiliated with or endorsed by OFAC or the U.S. Treasury.

The SDN list is a work of the U.S. government and is in the public domain.
