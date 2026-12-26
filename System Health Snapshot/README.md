# PySentinel - Week 1: System Health Snapshot

A simple Python script that prints a health report of your computer and saves a summary to a log file.
Built as Week 1 of the SkillMe Python internship.

## Features

- Shows total, used and free disk space
- Calculates the size of a folder, including its subfolders
- Lists the 5 largest files
- Shows sizes in B, KB, MB or GB
- Saves one summary line to `health_log.txt` on every successful run
- Shows a friendly message if the folder does not exist
- Skips files that cannot be read

## Requirements

Python 3.6 or newer. Only the standard library is used (`os`, `shutil`, `datetime`), so there is nothing to install.

## How to Run

1. Open a terminal in the folder that contains `monitor.py`.
2. Run:

       python monitor.py

3. Enter a folder path, such as `C:\Users\YourName\Downloads`, or press Enter to scan the current folder.

`health_log.txt` is created in the folder you run the command from.

## Sample Output

    Folder to scan (press Enter for current folder): "D:\Skill Me\Project 1"
    ----- SYSTEM HEALTH REPORT -----
    Time: 2026-12-25 16:46:15
    Disk total: 238.3 GB
    Disk used: 14.4 GB
    Disk free: 223.9 GB
    Folder size: 6.8 KB
    Top 5 largest files:
    3.1 KB - D:\Skill Me\Project 1\monitor.py
    2.2 KB - D:\Skill Me\Project 1\week1-system-health\monitor.py
    733 B - D:\Skill Me\Project 1\week1-system-health\README.md
    733 B - D:\Skill Me\Project 1\README.md
    87 B - D:\Skill Me\Project 1\health_log.txt

## Log Format (example values)

    2026-12-25 15:30:00 | free disk: 55.8% | folder size: 1.0 GB

## Functions

| Function | Purpose |
|---|---|
| `disk_usage(path)` | Returns total, used and free space in GB |
| `get_files(path)` | Collects the size and path of every file |
| `folder_size(path)` | Adds up all file sizes |
| `largest_files(path, n)` | Returns the `n` biggest files |
| `human_size(num_bytes)` | Converts bytes into readable units |

## What I Learned

- Using the `os`, `shutil` and `datetime` modules
- Getting disk space with `shutil.disk_usage`
- Walking through folders with `os.walk`
- Finding file sizes and the largest files
- Converting bytes into KB, MB and GB
- Writing reusable functions
- Handling unreadable files with `try` and `except`
- Appending to a log file without erasing old lines
