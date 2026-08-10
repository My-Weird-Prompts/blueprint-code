# BP-17.4 — The My Weird Prompts Blueprint
# Chapter 17
#
# Excerpted from: modal_app/stages/web_endpoints.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    valid_minutes = {10, 15, 20, 25, 30, 35, 40, 45, 60, 90}
    # ...
    _legacy_map = {
        "quick": 10, "compact": 15, "short": 25, "standard": 25,
        "medium": 30, "extended": 45, "deep_dive": 60, "roundtable": 60,
    }
    # ...
    if value not in valid_minutes:
        return None
    if value == 25:
        return None  # 25 is the default, no override needed
    return value
