#!/usr/bin/env python3
"""Control the antenna switch over WiFi. Needs only Python 3.

  python3 antenna.py status          show what is selected
  python3 antenna.py 2               select antenna 2
  python3 antenna.py off             disconnect every antenna
  python3 antenna.py update FILE     install new firmware

Set these once to save typing:
  ANTENNA_KEY   your control key (asked for if not set)
  ANTENNA_HOST  the switch's address (default antenna-switch.local)
"""
import argparse
import getpass
import json
import os
import sys
import urllib.error
import urllib.request


def call(host, path, key=None, data=None, headers=None, timeout=10):
    """Send one request to the switch and return its reply. data makes it a POST."""
    headers = dict(headers or {})
    if key is not None:
        headers["X-Key"] = key
    request = urllib.request.Request(f"http://{host}{path}", data=data, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as reply:
            return json.load(reply)
    except urllib.error.HTTPError as error:
        try:
            message = json.load(error)["error"]
        except (ValueError, KeyError):
            message = f"HTTP error {error.code}"
        sys.exit(f"The switch refused: {message}")
    except (OSError, ValueError) as error:
        sys.exit(f"Could not reach the switch at {host}: {getattr(error, 'reason', error)}")


def show(status):
    antenna = status["antenna"]
    print(f"Antenna {antenna} is connected" if antenna else "No antenna is connected")
    print(f"Supply {status['volts']} V, WiFi {status['wifi_dbm']} dBm, firmware {status['version']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", help="status, an antenna number, off, or update")
    parser.add_argument("file", nargs="?", help="firmware file, for update")
    parser.add_argument("--host", default=os.environ.get("ANTENNA_HOST", "antenna-switch.local"))
    args = parser.parse_args()
    command = args.command.lower()

    if command == "status":
        show(call(args.host, "/api/status"))
        return
    if command == "update":
        if not args.file:
            parser.error("update needs a firmware file")
        try:
            with open(args.file, "rb") as f:
                firmware = f.read()
        except OSError as error:
            sys.exit(f"Could not read the file: {error}")
    elif command != "off" and not command.isdecimal():
        parser.error(f"unknown command: {args.command}")

    key = os.environ.get("ANTENNA_KEY") or getpass.getpass("Control key: ")
    if command == "update":
        mark = "antenna-switch-firmware"
        body = (
            f'--{mark}\r\nContent-Disposition: form-data; name="firmware"; filename="firmware.bin"\r\n'
            "Content-Type: application/octet-stream\r\n\r\n"
        ).encode() + firmware + f"\r\n--{mark}--\r\n".encode()
        print("Sending. This takes about a minute. Do not turn off the power.")
        call(args.host, "/api/update", key, body, {"Content-Type": f"multipart/form-data; boundary={mark}"}, 180)
        print("Done. The switch is restarting.")
    else:
        antenna = 0 if command == "off" else int(command)
        show(call(args.host, f"/api/select?antenna={antenna}", key, b""))


if __name__ == "__main__":
    main()
