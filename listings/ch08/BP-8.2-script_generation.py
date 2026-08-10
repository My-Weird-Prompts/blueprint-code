# BP-8.2 — The My Weird Prompts Blueprint
# Chapter 8
#
# Excerpted from: pipeline/core/script_generation.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # ...
    if word_count > int(effective_max * 1.05):
        # ...
        script = _trim_script(script, effective_max, episode_plan)
        word_count = len(script.split())
    # ...
    expand_threshold = int(effective_min * 0.9)
    if word_count < expand_threshold:
        # ...
        pre_expand_count = word_count
        script = _expand_script(script, effective_min, episode_plan)
        word_count = len(script.split())
        # ...
        if word_count < expand_threshold and word_count > pre_expand_count:
            # ...
            script = _expand_script(script, effective_min, episode_plan)
            word_count = len(script.split())
