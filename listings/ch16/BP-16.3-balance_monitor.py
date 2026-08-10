# BP-16.3 — The My Weird Prompts Blueprint
# Chapter 16
#
# Excerpted from: modal_app/stages/balance_monitor.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

@app.function(
    image=pipeline_image,
    secrets=[secrets],
    schedule=modal.Cron("0 6 * * *"),  # daily 06:00 UTC
    timeout=180,
)
def poll_api_balances():
    """Poll provider balances/spend and persist to the
    api_balances table."""
    # ...
    rows = []
    for name, fetcher in (("deepseek", _fetch_deepseek),
                          ("exa", _fetch_exa)):
        try:
            fetched = fetcher()
            rows.extend(fetched)
            # ...
        except Exception as e:
            print(f"  [balances] {name} fetch failed: {e}")
            rows.append({"provider": name, "kind": "error",
                         "raw": {"error": str(e)[:500]}})
