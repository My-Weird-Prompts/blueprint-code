# BP-5.3 — The My Weird Prompts Blueprint
# Chapter 5
#
# Excerpted from: modal_app/generic_handlers/script_modes.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

@register_script_generator("panel")
def panel_generator(
    *, topic=None, context=None, host_notes=None, hosts=None,
    hook_result=None, format_params=None, type_config=None,
):
    # ... prompt-module imports ...
    ctx = prepare_section_context(
        topic=topic, context=context, host_notes=host_notes,
        planning_prompt_fn=get_panel_planning_prompt,
        planning_mode="agent",
        episode_length=(format_params or {}).get("episode_length"),
    )
    panel_model = get_model("panel")
    common_tail = (
        ctx["date_context"] + ctx["grounding_note"]
        + ctx["episode_section"] + ctx["host_notes_section"]
    )

    # Round 1
    full_r1 = (
        get_round_1_prompt(topic=topic, context=context)
        + common_tail + ctx["research_section"]
    )
    round_1 = run_section(
        prompt=full_r1, model=panel_model, stage="panel",
        max_tokens=8000, temperature=0.8,
        min_words=1500, label="panel:round1",
    )

    # ... Round 2, one call per panelist, then a closing call ...

    script = round_1 + "\n\n" + round_2 + "\n\n" + closing
    return finalize_script(
        script=script, transcript=ctx["transcript"],
        episode_plan=ctx["episode_plan"], model_name=panel_model,
        # ...
    )
