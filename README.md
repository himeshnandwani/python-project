# Weekly Study Time Tracker

A menu-driven Python console app that records study sessions over one week, saves them to a CSV file, analyses them with NumPy and Pandas, and draws charts with Matplotlib.

## Program Plan (Phase 1)

**Record fields**

| Field | Type | Rule |
|---|---|---|
| `day` | int | 1-7 (1 = Monday) |
| `subject` | str | non-empty, no commas |
| `minutes` | int | positive whole number |

**Structure**

- `StudySession` class: constructor stores `day`, `subject`, `minutes`; `to_row()` and `__str__()` helpers.
- Input functions: `read_day()`, `read_subject()`, `read_minutes()` validate each field.
- Storage functions: `save_session()`, `load_sessions()`, `load_dataframe()`.
- Menu functions: `add_session()`, `view_sessions()`, `show_summary()`, `show_charts()`.
- `main()` runs a `while True` loop that reads the menu choice and calls the matching function until the user chooses 5.

**Menu**

```
1. Add a study session
2. View saved sessions
3. Show summary
4. Display charts
5. Exit
```

## Setup and Run

```bash
pip install -r requirements.txt
python study_tracker.py
```

`study_log.csv` (12 sample sessions, 3 subjects, 7 days) is included. New sessions are appended to it. If it is deleted, option 1 recreates it. `sample_study_log.csv` is a backup copy of the original data.

Charts are saved to `charts/` when you choose option 4.

## Sample CSV

```
day,subject,minutes
1,Python,45
1,Maths,30
2,Python,60
2,Statistics,40
3,Maths,50
3,Statistics,35
4,Python,90
5,Maths,25
5,Statistics,55
5,Python,30
6,Python,75
7,Maths,40
```

## Sample Output (Phases 2 and 3)

```
--- Saved sessions (12) ---
 1. Mon (day 1) | Python       | 45 min
 2. Mon (day 1) | Maths        | 30 min
 ...
12. Sun (day 7) | Maths        | 40 min

--- Study Time Statistics (NumPy) ---
Total study time     : 575 minutes
Average per session  : 47.92 minutes
Longest session      : 90 minutes

--- Total minutes by subject (Pandas) ---
Maths         145
Python        300
Statistics    130

--- Total minutes by day (Pandas) ---
1     75
2    100
3     85
4     90
5    110
6     75
7     40
```

## Charts (Phase 4)

![Total minutes by subject](charts/minutes_by_subject.png)
![Total minutes by day](charts/minutes_by_day.png)

## Test Results (Phase 5)

| # | Test | Input | Result |
|---|---|---|---|
| 1 | Valid entry | Option 1, day `2`, subject `Python`, minutes `50` | `Saved: Tue (day 2) \| Python \| 50 min`. Viewing sessions then showed it as record 13. **Pass** |
| 2 | Invalid minutes | Option 1, day `3`, subject `Maths`, minutes `abc` (also tested `-20`) | `Error: minutes must be a whole number (e.g. 45).` and `Error: minutes must be a positive number.` Nothing was saved and the menu continued. **Pass** |
| 3 | Missing CSV | `study_log.csv` deleted, then options 2, 3, 4 | `Error: study_log.csv not found. Add a session first to create it.` No crash. **Pass** |

## Observations

1. **Python dominates the week.** The bar chart shows Python at 300 minutes, more than double Maths (145) and Statistics (130), so most study time goes to one subject. Maths and Statistics may need more time to balance the week.
2. **Study time peaks on Friday and drops sharply by Sunday.** The line chart shows a high of 110 minutes on Friday and a low of 40 on Sunday, with Tuesday (100) the next strongest day. Sunday has the least study time, so it is a good day to schedule extra revision.
