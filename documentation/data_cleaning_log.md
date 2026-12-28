# Data cleaning log

Raw file: 8,807 rows, 12 columns. Cleaned file: 8,807 rows, 12 columns.

| Step | Finding | Action |
|---|---|---|
| Duplicate rows | 0 | No rows removed |
| Repeated show_id | 0 | No rows removed |
| Misplaced values | 3 durations (74, 84, 66 min) in `rating` | Moved to `duration` |
| Missing `director` | 2,634 | Marked Not Available |
| Missing `cast` | 825 | Marked Not Available |
| Missing `country` | 831 | Marked Not Available |
| Missing `date_added` | 10 | Marked Not Available |
| Missing `rating` | 4 | Marked Not Available |
| Missing `duration` | 3 | Recovered from rating |
| Leading or trailing spaces | `title`: 1, `date_added`: 88 | Trimmed |
| Date format | Text such as "September 24, 2021" | Converted to YYYY-MM-DD |
| Numbers | `release_year` already numeric | No change |
| Category labels | `type` and `rating` reviewed | No spelling changes |

After the move, 7 ratings are Not Available (4 originally blank and 3 misplaced).
Repeated spaces inside some text values were left as they are.
