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

def walk(ftp, path):
    """Recursively list directories and files."""
    try:
        ftp.cwd(path)
    except ftplib.error_perm as e:
        log(f"[!] Cannot cwd to