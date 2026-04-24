```python
#!/usr/bin/env python3
import ftplib, os, traceback

HOST = "192.168.1.33"
USER = "anonymous"
PASS = "anonymous"
OUTPUT = "/tmp/ftp_tree.txt"

def log(msg):
    with open(OUTPUT, "a") as f:
        f.write(msg + "\n")

def walk(ftp, cur_path):
    """Recursively list directories and files from cur_path."""
    try:
        ftp.cwd(cur_path)
    except ftplib.error_perm as e:
        log(f"[!] CWD failed for