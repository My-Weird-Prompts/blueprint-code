# BP-8.4 — The My Weird Prompts Blueprint
# Chapter 8
#
# Excerpted from: pipeline/core/script_polish.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def polish_script(script: str) -> tuple[str, dict]:
    # ...
    # Filler praise first — it often covers the sycophantic opener that
    # would otherwise be exposed as the new line-start after the strip.
    # ...
    try:
        script, filler_count = _strip_filler_praise(script)
        stats["filler_praise_stripped"] = filler_count
    except Exception as e:
        stats["filler_error"] = str(e)

    opener_total = 0
    for _pass in range(2):
        try:
            script, opener_count = _strip_sycophantic_openers(script)
            opener_total += opener_count
            if opener_count == 0:
                break
        except Exception as e:
            stats["opener_error"] = str(e)
            break
    stats["sycophantic_openers_stripped"] = opener_total
    # ...
        script, freq_stats = _apply_frequency_caps(script)
    # ...
        script, conj_count = _cap_conjunction_openers(script)
    # ...
        script, neg_count = _cap_negation_fragments(script)
    # ...
    return script, stats
