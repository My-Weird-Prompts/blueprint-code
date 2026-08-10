# BP-14.1 — The My Weird Prompts Blueprint
# Chapter 14
#
# Excerpted from: pipeline/core/script_generation.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # Build full prompt — use custom system prompt if provided
    # (e.g. panel episodes)
    base_prompt = custom_system_prompt if custom_system_prompt else
        get_script_prompt(host_name=prompt_host_name,
        co_host_name=prompt_co_host_name, variant=prompt_variant)
    # prompt_prefix is the full shared context WITHOUT the final task
    # instruction.
    # Single-shot mode appends length_instruction; chunked mode appends
    # per-section task instructions.
    prompt_prefix = f"""{base_prompt}{host_override_section
        if not custom_system_prompt else ''}{date_context}
        {grounding_instruction}{text_prompt_section}{episode_section}
        {similar_episodes_section}{plan_section}{sender_section}
        {host_notes_section}{context_section}{memory_section}
        {features_section}{series_section}{attachment_section}
        {image_section}

## USER'S PROMPT TO DISCUSS:
{transcript}
{audio_instruction}{research_section}
"""
    full_prompt = prompt_prefix + length_instruction
