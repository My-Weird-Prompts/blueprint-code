# BP-15.2 — The My Weird Prompts Blueprint
# Chapter 15
#
# Excerpted from: pipeline/core/script_parser.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    for match in split_candidates:
        split_pos = search_start + match.start() + 1  # +1 to skip the \n
        first_half = script[:split_pos].strip()
        second_half = script[split_pos:].strip()

        # Compare the first 200 chars of each half
        first_start = first_half[:200].strip()
        second_start = second_half[:200].strip()

        if first_start == second_start:
