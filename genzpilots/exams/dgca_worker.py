import os
import sys
import threading
import time

_started = False
CHECK_EVERY_SECONDS = 15 * 60


def _should_start():
    if os.environ.get("DGCA_SYNC_WORKER", "1") == "0":
        return False
    args = " ".join(sys.argv).lower()
    blocked = (
        "migrate",
        "makemigrations",
        "sync_dgca_updates",
        "load_questions",
        "collectstatic",
        "shell",
        "test",
        "createsuperuser",
        "check_pariksha",
    )
    return not any(word in args for word in blocked)


def start_dgca_worker():
    global _started
    if _started or not _should_start():
        return
    _started = True

    def loop():
        from django.db import close_old_connections

        from exams.dgca_sync import sync_dgca_updates

        while True:
            close_old_connections()
            try:
                sync_dgca_updates(force=False)
            except Exception:
                pass
            close_old_connections()
            time.sleep(CHECK_EVERY_SECONDS)

    thread = threading.Thread(target=loop, name="dgca-sync-worker", daemon=True)
    thread.start()
