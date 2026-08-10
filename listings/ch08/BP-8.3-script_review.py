# BP-8.3 — The My Weird Prompts Blueprint
# Chapter 8
#
# Excerpted from: pipeline/core/script_review.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    from ..config.routes import DEFAULT_SCRIPT_MODEL
    review_model = script_model_id or DEFAULT_SCRIPT_MODEL
    # ...
        edited = call_llm(
            prompt=prompt,
            model=review_model,
            stage="script_review",
            max_tokens=12000,
            temperature=0.4,
        )
    # ...
        if not edited or len(edited) < 1000:
            # ...
            return script, {"enabled": False,
                            "error": "Empty or too-short response"}
    # ...
        if shrinkage > 0.10:
            # ...
            return script, {"enabled": False,
                            "error": f"Script shrunk by {shrinkage:.0%}"}
    # ...
        if bloat > 0.40:
            # ...
            return script, {"enabled": False,
                            "error": f"Script bloated by {bloat:.0%}"}
