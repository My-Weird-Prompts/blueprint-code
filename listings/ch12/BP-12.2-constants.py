# BP-12.2 — The My Weird Prompts Blueprint
# Chapter 12
#
# Excerpted from: pipeline/config/constants.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def get_prompt_version() -> str:
    """Get prompt version from DB, falling back to PROMPT_VERSION."""
    try:
        from pipeline.database.config_loader import get_pipeline_setting
        result = get_pipeline_setting("prompt_version")
        if result:
            return result
    except Exception:
        pass
    return PROMPT_VERSION
