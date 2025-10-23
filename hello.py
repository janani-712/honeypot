#!/usr/bin/env python3
"""
simple_honeypot.py

Lightweight honeypot simulator:
- Listens on multiple TCP ports
- Returns fake banners and simple prompt for interactive ports
- Logs connection metadata and session activity to JSON files
- DOES NOT execute any attacker-provided input (safe-by-design)

Run in an isolated VM or on a host you control. Use only with permission.
"""

from __future__ import annotations
import socket
import threading
import datetime
import os
import uuid
import signal
import sys
import json
import argparse

# ------------------------------
# Configuration (edit as needed)
# ------------------------------
LISTEN_ADDR = "0.0.0.0"
PORTS = [2222, 2323, 8080]  # default high ports (avoid root). 2222~ssh, 2323~telnet, 8080~http
LOG_DIR = "honeypot_logs"
FAKE_BANNERS = {
    2222: b"SSH-2.0-OpenSSH_7.9p1 Debian-10\n",
    2323: b"Welcome to Debian telnetd 1.2.3\n",
    8080: b"HTTP/1.1 200 OK\r\nServer: Apache/2.4.29 (Ubuntu)\r\nContent-Length: 0\r\n\r\n",
}
FAKE_PROMPT = b"root@server:~$ "
SESSION_TIMEOUT = 300  # seconds of idle time before closing session

# Ensure log directory exists
os.makedirs(LOG_DIR, exist_ok=True)

# ------------------------------
# Helper functions
# ------------------------------
def make_session_filename(prefix: str, service_port: int) -> str:
    ts = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    uid = uuid.uuid4().hex[:8]
    return f"{prefix}_{service_port}_{ts}_{uid}.json"

def write_session_file(path: str, data: dict):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)

def append_session_activity(path: str, activity: dict):
    # read-modify-write small JSON: safe for low concurrency
    try:
        with open(path, "r", encoding="utf-8") as fh:
            content = json.load(fh)
    except Exception:
        content = {"activities": []}
    content.setdefault("activities", []).append(activity)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(content, fh, ensure_ascii=False, indent=2)

# ------------------------------
# Per-client handler
# ------------------------------
def handle_client(client_sock: socket.socket, addr: tuple, service_port: int):
    client_sock.settimeout(SESSION_TIMEOUT)
    remote_ip, remote_port = addr
    ts = datetime.datetime.utcnow().isoformat() + "Z"
    session_file = make_session_filename("session", service_port)
    session_path = os.path.join(LOG_DIR, session_file)

    meta = {
        "session_file": session_file,
        "started_at": ts,
        "service_port": service_port,
        "remote_ip": remote_ip,
        "remote_port": remote_port,
        "local_ip": client_sock.getsockname()[0],
        "local_port": client_sock.getsockname()[1],
    }

    print(f"[{ts}] Connection from {remote_ip}:{remote_port} -> port {service_port}")
    write_session_file(session_path, {"meta": meta, "activities": []})

    try:
        # send banner if configured
        banner = FAKE_BANNERS.get(service_port)
        if banner:
            try:
                client_sock.sendall(banner)
            except Exception:
                pass

        # handle interactive-like ports
        if service_port in (2222, 2323):
            try:
                client_sock.sendall(b"\n" + FAKE_PROMPT)
            except Exception:
                pass

            while True:
                try:
                    data = client_sock.recv(4096)
                except socket.timeout:
                    print(f"[{datetime.datetime.utcnow().isoformat()}Z] Session timeout for {remote_ip}:{remote_port}")
                    break
                except Exception as e:
                    print("Recv exception:", e)
                    break

                if not data:
                    break

                # Record activity safely (do not execute)
                activity = {
                    "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
                    "raw_bytes_repr": repr(data),
                    "decoded_text": data.decode("utf-8", errors="replace")
                }
                append_session_activity(session_path, {"type": "recv", "data": activity})

                # send a canned response (do NOT reflect or execute)
                response = b"\n[honeypot] command received (not executed).\n" + FAKE_PROMPT
                try:
                    client_sock.sendall(response)
                except Exception:
                    break

        else:
            # non-interactive: read once (like HTTP) then close
            try:
                data = client_sock.recv(4096)
                if data:
                    activity = {
                        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
                        "raw_bytes_repr": repr(data),
                        "decoded_text": data.decode("utf-8", errors="replace")
                    }
                    append_session_activity(session_path, {"type": "recv", "data": activity})
            except Exception:
                pass

    except Exception as e:
        print("Exception in handler:", e)
    finally:
        try:
            client_sock.close()
        except Exception:
            pass
        end_ts = datetime.datetime.utcnow().isoformat() + "Z"
        append_session_activity(session_path, {"type": "meta", "data": {"ended_at": end_ts}})
        print(f"[{end_ts}] Closed session {session_file} for {remote_ip}:{remote_port}")

# ------------------------------
# Listener thread per port
# ------------------------------
def start_listener(port: int, bind_addr: str = LISTEN_ADDR):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((bind_addr, port))
    s.listen(100)
    print(f"[+] Listening on {bind_addr}:{port}")
    try:
        while True:
            try:
                client_sock, addr = s.accept()
            except OSError:
                break
            t = threading.Thread(target=handle_client, args=(client_sock, addr, port), daemon=True)
            t.start()
    except Exception as e:
        print(f"Listener on port {port} error: {e}")
    finally:
        s.close()

# ------------------------------
# Signal handler for graceful shutdown
# ------------------------------
def signal_handler(sig, frame):
    print("Shutting down honeypot...")
    sys.exit(0)

# ------------------------------
# Main
# ------------------------------
def parse_args():
    p = argparse.ArgumentParser(description="Simple Honeypot Simulator")
    p.add_argument("--ports", "-p", nargs="+", type=int, help="Ports to listen on (space separated)")
    p.add_argument("--logdir", "-l", type=str, help="Directory to write logs")
    return p.parse_args()

def main():
    args = parse_args()
    global PORTS, LOG_DIR
    if args.ports:
        PORTS = args.ports
    if args.logdir:
        LOG_DIR = args.logdir
        os.makedirs(LOG_DIR, exist_ok=True)

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    threads = []
    for port in PORTS:
        t = threading.Thread(target=start_listener, args=(port,), daemon=True)
        t.start()
        threads.append(t)

    # Keep the main thread alive
    print("Honeypot started. Press Ctrl+C to stop.")
    try:
        while True:
            signal.pause()
    except Exception:
        pass

if __name__ == "__main__":
    main()
