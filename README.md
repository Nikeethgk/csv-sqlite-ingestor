# CSV SQLite Ingestor

A Python script that reads user data from a CSV file, validates names and email addresses, skips duplicate entries, and stores the clean records in a local SQLite database.

## Setup

No external packages are needed—this runs entirely on Python's built-in standard library (`csv`, `sqlite3`, `re`, `argparse`).

## How to Run

Run with the included sample CSV file:

```bash
python main.py
```

Or pass your own CSV and database paths:

```bash
python main.py --csv your_file.csv --db users.db
```

## Sample Output

```text
File Processed   : sample_users.csv
New Users Added  : 4
Duplicates Found : 0
Invalid Rows     : 0

Current Database Records:
  [1] Akanksha Rawat,akansha.r@example.com
  [2] Monika S,monika.s@example.com
  [3] Nat Natraj,nat.natraj@example.com
  [4] Divya Sundaram <divya.s@example.com>
```
