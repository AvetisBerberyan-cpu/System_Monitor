# snapshot

A lightweight CLI tool that monitors system resources and writes periodic snapshots to the console and a JSON file.

---

## Features

- Captures CPU, memory, swap, and process statistics
- Configurable snapshot interval and count
- Outputs to **stdout** (console) and a **JSON file** simultaneously
- Each snapshot is written as a single JSON line for easy parsing

---

## Requirements

- Python 3.8+
- [psutil](https://pypi.org/project/psutil/) ≥ 5.9.0 (installed automatically)

---

## Installation

```bash
pip install -r requirements.txt
pip install .
```

Or directly:

```bash
pip install -U ./snapshot
```

---

## Usage

```bash
snapshot [-h] [-i INTERVAL] [-f FILE] [-n COUNT]
```

### Options

| Flag | Description                          | Default         |
| ---- | ------------------------------------ | --------------- |
| `-i` | Interval between snapshots (seconds) | `30`            |
| `-f` | Output JSON file path                | `snapshot.json` |
| `-n` | Number of snapshots to capture       | `20`            |

### Examples

```bash
# Default: 20 snapshots, 30-second interval
snapshot

# Snapshot every second, 10 times, save to my_log.json
snapshot -i 1 -n 10 -f my_log.json

# Fast snapshots for testing
snapshot -i 1
```

---

## Output Format

Each snapshot written to file (one JSON object per line):

```json
{
  "Tasks": {
    "total": 440,
    "running": 1,
    "sleeping": 354,
    "stopped": 1,
    "zombie": 0
  },
  "%CPU": { "user": 14.4, "system": 2.2, "idle": 82.7 },
  "KiB Mem": { "total": 16280636, "free": 335140, "used": 11621308 },
  "KiB Swap": { "total": 16280636, "free": 335140, "used": 11621308 },
  "Timestamp": 1624400255
}
```

> **Note:** The output file is cleared every time the tool starts.

---

## Project Structure

```
snapshot/
├── __init__.py
├── snapshot.py      ← SystemMonitor, FileHandler, ConsoleHandler, main()
├── README.md
├── requirements.txt
setup.py
```

---
