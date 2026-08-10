# BP-10.1 — The My Weird Prompts Blueprint
# Chapter 10
#
# Excerpted from: pipeline/audio/midroll.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Cue patterns, most-specific first. Matched case-insensitively as
# substrings.
_CUE_PATTERNS = [
    "and now a message from our advertiser",
    "now a message from our advertiser",
    "a message from our advertiser",
    "message from our advertiser",
    "word from our sponsor",
    "message from our sponsor",
]

# ...

    # Locate insertion point
    cue_idx = _find_cue_index(segment_data)
    if cue_idx is not None:
        insert_after = cue_idx
        info["method"] = "cue"
    else:
        insert_after = len(segment_files) // 2 - 1
        info["method"] = "fallback-midpoint"
