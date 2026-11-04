"""Keep Genz Pilots listening on http://127.0.0.1:8000 so the app stays open."""

from __future__ import annotations

import os
import socket
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

HOST = "0.0.0.0"
PORT = 8000


def port_open() -> bool:
    sock = socket.socket()
    sock.settimeout(0.4)
    try:
        sock.connect(("127.0.0.1", PORT))
        return True
    except OSError:
        return False
    finally:
        sock.close()


def serve_forever() -> None:
    from waitress import serve
    from genzpilots.wsgi import application

    serve(application, host=HOST, port=PORT, threads=8, ident="GenzPilots")


def main() -> None:
    while True:
        if port_open():
            time.sleep(8)
            continue
        try:
            serve_forever()
        except OSError:
            time.sleep(3)
        except Exception:
            time.sleep(3)


if __name__ == "__main__":
    main()
