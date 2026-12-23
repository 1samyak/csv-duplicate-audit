# CSV Duplicate Audit

Find duplicate records by one or more exact-value key columns, without modifying the source.

```
python duplicate_audit.py people.csv --key region --key user_id
python -m unittest -v
```

Output is JSON: records scanned, duplicate group/row counts and physical line numbers for every group in discovery order. Values themselves are not printed. Blank key components are treated as missing and reported separately rather than grouped. Leading/trailing spaces are trimmed, comparisons are case sensitive. Memory scales with number of rows and keys.

Python 3.10+; standard library only. MIT licensed.
