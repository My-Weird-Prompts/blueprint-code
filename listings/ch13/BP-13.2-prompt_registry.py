# BP-13.2 — The My Weird Prompts Blueprint
# Chapter 13
#
# Excerpted from: pipeline/config/prompt_registry.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def get_template(
    prompt_key: str,
    episode_type: str = None,
    variant: str = "default",
) -> Optional[str]:
    # ...
    # Try DB first
    try:
        from pipeline.database.config_loader import get_system_prompt
        db_prompt = get_system_prompt(prompt_key, episode_type,
                                      variant=variant)
        if db_prompt is not None:
            return db_prompt
    except Exception:
        pass

    # Fall back to hardcoded (variant-aware)
    return _get_hardcoded(prompt_key, episode_type, variant)
