"""Report duplicates and missing keys from CSV input."""
import argparse
import csv
import json


def find_duplicates(stream, keys):
    reader = csv.DictReader(stream)
    header = reader.fieldnames or []
    if not keys or len(set(keys)) != len(keys):
        raise ValueError("specify distinct key columns")
    if not set(keys) <= set(header) or len(header) != len(set(header)):
        raise ValueError("missing key columns or duplicate headers")
    groups = {}
    missing = []
    rows = 0
    for row in reader:
        rows += 1
        line = reader.line_num
        if None in row or any(value is None for value in row.values()):
            raise ValueError(f"ragged row {line}")
        key = tuple(row[name].strip() for name in keys)
        if not all(key):
            missing.append(line)
        else:
            groups.setdefault(key, []).append(line)
    duplicates = [lines for lines in groups.values() if len(lines) > 1]
    return {"rows": rows, "duplicate_groups": len(duplicates),
            "duplicate_rows": sum(len(lines) - 1 for lines in duplicates),
            "groups": duplicates, "missing_key_lines": missing}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--key", action="append", required=True)
    args = p.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as f:
            print(json.dumps(find_duplicates(f, args.key), indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
