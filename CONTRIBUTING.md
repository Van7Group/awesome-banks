# Contributing to Awesome Banks

Thanks for helping keep this list accurate. Changes arrive as pull requests, one topic per PR.

## What belongs here

- a banking institution — central bank, commercial bank, investment bank, neobank with a banking licence, or a primary resource about banks;
- a stable public HTTPS URL, preferably the institution's own site rather than a news article or aggregator;
- an institution that still operates. Merged-away or liquidated banks are removed rather than kept with a warning.

## What does not belong here

- payday lenders, loan sharks, and unlicensed "banks" — a banking licence or an explicit equivalent status is the bar;
- mirrors, fan pages, or a second URL for an institution already listed;
- rankings and promotional content about individual banks — this directory links to institutions and primary resources only.

## Entry format

```markdown
- [Name](https://example.org/) — lowercase description ending with a period.
```

- one entry per line, no wrapping;
- the em dash (—) with one space on each side;
- descriptions start lowercase (proper nouns and acronyms excepted), say what the institution is or does, and stay within roughly 25–200 characters;
- entries are alphabetized by name inside their section.

## Machine-readable records

Add banks to the YAML files in `seeds/` (one record per bank, grouped by theme), then rebuild:

```bash
python scripts/build.py     # regenerates data/banks.csv + docs/index.md
python scripts/validate.py  # schema + uniqueness checks, exits 1 on error
python scripts/lint.py      # README format, ordering, duplicates, contents table
```

The build also imports bank records from the sibling
[awesome_companies](https://github.com/Van7Group/awesome-companies) repository when it
is present next to this one; seeds always win over the import.

## Checking links

```bash
python scripts/check_links.py
```

Probes every URL in README.md concurrently. Publishers that reject automated clients
(401, 403, 429) are reported as blocked rather than dead, so they do not fail the run.
The same check runs in the manual `Links` GitHub workflow.