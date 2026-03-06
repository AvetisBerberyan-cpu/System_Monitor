"""System monitor — captures periodic resource snapshots."""

import os
import json
import time
import argparse

import psutil


class SystemMonitor:
    """Collects system resource snapshots using psutil."""

    def collect(self) -> dict:
        """Capture a single snapshot of system state and return it as a dict."""
        cpu_times = psutil.cpu_times_percent(interval=None)
        virtual_mem = psutil.virtual_memory()
        swap_mem = psutil.swap_memory()
        processes = self._count_processes()

        return {
            "Tasks": {
                "total": processes["total"],
                "running": processes["running"],
                "sleeping": processes["sleeping"],
                "stopped": processes["stopped"],
                "zombie": processes["zombie"],
            },
            "%CPU": {
                "user": round(cpu_times.user, 1),
                "system": round(cpu_times.system, 1),
                "idle": round(cpu_times.idle, 1),
            },
            "KiB Mem": {
                "total": virtual_mem.total // 1024,
                "free": virtual_mem.free // 1024,
                "used": virtual_mem.used // 1024,
            },
            "KiB Swap": {
                "total": swap_mem.total // 1024,
                "free": swap_mem.free // 1024,
                "used": swap_mem.used // 1024,
            },
            "Timestamp": int(time.time()),
        }

    def _count_processes(self) -> dict:
        """Count processes grouped by their status."""
        counts = {"total": 0, "running": 0, "sleeping": 0, "stopped": 0, "zombie": 0}
        for proc in psutil.process_iter(["status"]):
            try:
                status = proc.info["status"]
                counts["total"] += 1
                if status == psutil.STATUS_RUNNING:
                    counts["running"] += 1
                elif status in (psutil.STATUS_SLEEPING, psutil.STATUS_IDLE):
                    counts["sleeping"] += 1
                elif status == psutil.STATUS_STOPPED:
                    counts["stopped"] += 1
                elif status == psutil.STATUS_ZOMBIE:
                    counts["zombie"] += 1
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                counts["total"] += 1
        return counts


class FileHandler:
    """Writes snapshot dicts to a JSON file, one record per line."""

    def __init__(self, filepath: str):
        self.filepath = filepath
        self._clear()

    def _clear(self):
        """Wipe the output file on startup."""
        with open(self.filepath, "w") as fh:
            fh.write("")

    def write(self, snapshot: dict):
        """Append a snapshot as a JSON line to the output file."""
        with open(self.filepath, "a") as fh:
            json.dump(snapshot, fh)
            fh.write("\n")


class ConsoleHandler:
    """Renders snapshot dicts to the terminal."""

    def write(self, snapshot: dict):
        """Clear the console and print the latest snapshot."""
        os.system("clear")
        print(snapshot, end="\r")


def main():
    parser = argparse.ArgumentParser(
        description="System monitor — captures periodic resource snapshots."
    )
    parser.add_argument(
        "-i", help="Interval between snapshots in seconds", type=int, default=30
    )
    parser.add_argument("-f", help="Output file name", default="snapshot.json")
    parser.add_argument(
        "-n", help="Quantity of snapshots to output", type=int, default=20
    )
    args = parser.parse_args()

    monitor = SystemMonitor()
    file_handler = FileHandler(args.f)
    console_handler = ConsoleHandler()

    for _ in range(args.n):
        snapshot = monitor.collect()
        console_handler.write(snapshot)
        file_handler.write(snapshot)
        time.sleep(args.i)


if __name__ == "__main__":
    main()
