Create a simple python app which would monitor your system/server. Output should be written to json file and stdout.

It should create snapshots of the state of the system each 30 seconds (configurable):

    {"Tasks": {"total": 440, "running": 1, "sleeping": 354, "stopped": 1, "zombie": 0},
    "%CPU": {"user": 14.4, "system": 2.2, "idle": 82.7},
    "KiB Mem": {"total": 16280636, "free": 335140, "used": 11621308},
    "KiB Swap": {"total": 16280636, "free": 335140, "used": 11621308},
    "Timestamp": 1624400255}

Output should be written to the console and  json file.

Timestamp is the current time timestamp without a float part.

Separate snapshots in json-file by new line.

  snapshot-util$ pip install -U ./snapshot-util
    snapshot-util$ snapshot -i 1
