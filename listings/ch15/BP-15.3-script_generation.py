# BP-15.3 — The My Weird Prompts Blueprint
# Chapter 15
#
# Excerpted from: pipeline/core/script_generation.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # ...
    # Single-shot cannot produce that seam. deepseek-v4-pro's 32k output
    # ceiling comfortably fits our largest budget (28k tokens for 60-min
    # episodes), and single-shot at temp 0.7 was the proven-stable path
    # from 05-19 to 06-20.
    # FORCE_CHUNKED=1 re-enables chunking for experiments / genuinely
    # huge episodes.
    use_chunked = (
        os.environ.get("FORCE_CHUNKED") == "1"
        and episode_plan is not None
        and len(episode_plan.segments) >= 2
        and not valid_image_paths
    )
