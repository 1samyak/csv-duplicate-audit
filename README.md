# CSV Duplicate Audit

Identify which physical CSV lines share a composite key, without printing those values or modifying the input. A handy check before adding a unique database constraint or deduplicating an export.

```sh
printf 'region,user_id\nwest,u1\nwest,u1\neast,u1\nwest,\n' > people.csv
python duplicate_audit.py people.csv --key region --key user_id
```

The result has four records, one duplicate group at lines 2 and 3, one redundant duplicate row, and a missing-key entry at line 5. Both parts of the key must match, so east/u1 is not part of the duplicate.

## Rules

The --key argument can be repeated, with unique names from the CSV header. Keys are case-sensitive strings trimmed at both ends. Blank components count as missing rather than grouping together. Duplicate or missing key columns and ragged rows fail. Each reported line number is the physical line at the end of that CSV record, which matters for quoted multiline records.

groups contains all duplicate-group line lists in discovery order; duplicate_rows counts copies beyond the first. The tool does not delete rows, attempt approximate matching or compare non-key fields. Memory grows with the number of keys and row indices. Line-number reports can still be sensitive, even without values.

A valid report exits 0 regardless of duplicates; invalid or unreadable input exits 2.

```sh
python -m unittest -v
```

Python 3.10+ with no third-party packages. MIT licensed.
