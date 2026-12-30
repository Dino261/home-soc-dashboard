# Home SOC Dashboard — Python (Firewall & Process Monitor)

A beginner-friendly **Home SOC Dashboard** written in Python using only built-in modules
(`subprocess`, `time`, `os`, `datetime`) — zero external dependencies.

It displays a live terminal dashboard showing Windows Firewall status across all profiles
and any running processes whose names match a suspicious keyword list, then refreshes
every 2 seconds.

> Part of the *Beginner Cybersecurity Projects in Python* series.

---

## Features

- Checks Windows Firewall state on all profiles via `netsh advfirewall`
- Scans running processes via `tasklist`
- Flags any process whose name contains a suspicious keyword
- Refreshes the terminal dashboard automatically every 2 seconds
- Standard library only — no `pip install` needed

---

## Requirements

- Windows 10 / 11
- Python 3.8 or newer
- Run the terminal as **Administrator** so `netsh advfirewall` can query firewall state

---

## How to Run

   ```bash
   python soc_dashboard.py
   ```

The dashboard refreshes 5 times, then exits. Press `Ctrl+C` to stop early.

---

## Example Output

```
======================================================
   HOME SOC DASHBOARD   14:32:07
======================================================
Firewall    : ON
Suspicious  : 1 process(es)
  - test_keylogger.exe        1234 Console     1  12,456 K
Total alerts: 1
Status      : ALERT
======================================================

Refreshing in 2 seconds...
```

When everything is clean:

```
Firewall    : ON
Suspicious  : 0 process(es)
Total alerts: 0
Status      : CLEAR
```

---

## How It Works

| Function | What it does |
|---|---|
| `check_firewall()` | Runs `netsh advfirewall show allprofiles state` and returns `True` if at least three profiles report `ON`. |
| `check_processes()` | Runs `tasklist` and returns any line containing a keyword from `SUSPICIOUS`. |
| `dashboard()` | Combines both checks, prints the dashboard, and computes a total alert count and status. |
| `__main__` | Clears the screen, draws the dashboard, sleeps 2 seconds, and repeats 5 times. |

The keyword list lives at the top of the file so you can extend it yourself:

```python
SUSPICIOUS = ["keylog", "spy", "stealer", "hack"]
```

---

## What You'll Learn

- Reading Windows Firewall state with `netsh advfirewall`
- Scanning running processes with `tasklist` and `subprocess.check_output`
- Combining multiple checks into a single alert count
- Building a live-refreshing terminal dashboard with `time.sleep` and `os.system("cls")`
- Formatting clean terminal output with f-strings
- Why name-based detection has real-world limits — a real keylogger can rename itself

---

## Important Safety Note

This tool is for **educational purposes only**.

Finding zero alerts does **not** mean your system is clean, as real threats can hide from
simple name checks. For real protection, use reputable antivirus software and never rely
on a single scanner.

---

## Link

- **Website:** www.gdydigital.com

---

## Series

**Beginner Cybersecurity Projects in Python**
