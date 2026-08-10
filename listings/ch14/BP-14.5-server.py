# BP-14.5 — The My Weird Prompts Blueprint
# Chapter 14
#
# Excerpted from: mcp-server/server.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # Format snippet → prepend to host_notes (resolved before payload
    # building so batch and single paths both inherit it).
    if format:
        snippet, fmt_error = _load_format_snippet(format)
        if fmt_error:
            return fmt_error
        block = f"FORMAT GUIDANCE ({format}):\n{snippet}"
        host_notes = f"{block}\n\n{host_notes}" if host_notes else block
