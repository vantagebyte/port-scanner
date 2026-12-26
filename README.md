# Port Scanner

A Python tool that checks which ports are open on a computer.

## Features
- Scans a range of ports using threads
- Names the service on each open port
- Re-checks ports that didn't answer
- Handles invalid addresses and port numbers
- Saves the open ports to `results.txt`

## How to run
Needs Python 3, with nothing extra to install.

```
python3 main.py
```

## Example output
```
Target (press Enter for this computer): 
Scanning 127.0.0.1
First port: 7990
Last port: 8010
Port 8000 is open (Test server)
20 ports closed
0 ports gave no answer
```

## What I learnt
- Using `socket` and `connect_ex` to check whether a port is open
- Setting timeouts so the scan doesn't hang on a port that never answers
- My threaded scan showed no errors but missed open ports, because ports that didn't answer were counted as closed. I fixed it by tracking them separately and re-checking them

## Responsible use
Only scan computers you own or have permission to scan.