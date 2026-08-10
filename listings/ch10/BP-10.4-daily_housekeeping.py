# BP-10.4 — The My Weird Prompts Blueprint
# Chapter 10
#
# Excerpted from: modal_app/stages/daily_housekeeping.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Registry. Add new chores here — name is what shows up in the logs.
TASKS = [
    ("spotify_ids", _task_sync_spotify_ids),
]

# ...

    results: dict[str, dict] = {}
    for name, fn in TASKS:
        print(f"[housekeeping] {name}")
        started = time.monotonic()
        try:
            result = fn(print) or {}
        except Exception as e:  # noqa: BLE001 — one chore must not
                                # kill the rest
            result = {"status": "error",
                      "error": f"{type(e).__name__}: {e}"[:500]}
            print(f"  [{name}] FAILED: {result['error']}")
        result["seconds"] = round(time.monotonic() - started, 1)
        results[name] = result
