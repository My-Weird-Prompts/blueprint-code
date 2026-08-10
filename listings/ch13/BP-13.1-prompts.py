# BP-13.1 — The My Weird Prompts Blueprint
# Chapter 13
#
# Excerpted from: pipeline/config/prompts.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def get_script_prompt(host_name: str = None, co_host_name: str = None,
                      variant: str = "default") -> str:
    """Get the formatted script generation prompt. Tries DB first,
    falls back to hardcoded."""
    from datetime import date
    from .prompt_registry import get_template
    from .character_cards import render_host_backgrounds
    from .world_context import get_current_world_context

    template = get_template("script_generation", variant=variant)
    if template is None:
        template = PODCAST_SCRIPT_PROMPT_TEMPLATE
