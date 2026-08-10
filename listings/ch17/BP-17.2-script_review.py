# BP-17.2 — The My Weird Prompts Blueprint
# Chapter 17
#
# Excerpted from: pipeline/core/script_review.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

        original_words = len(script.split())
        edited_words = len(edited.split())
        shrinkage = (original_words - edited_words
                     ) / original_words if original_words > 0 else 0

        if shrinkage > 0.10:
            print(f"  WARNING: Review reduced script by {shrinkage:.0%}"
                  " despite additive-only instructions")
            print("  Continuing with original script (fail-open)")
            return script, {"enabled": False,
                            "error": f"Script shrunk by {shrinkage:.0%}"}

        bloat = (edited_words - original_words
                 ) / original_words if original_words > 0 else 0
        # ...
