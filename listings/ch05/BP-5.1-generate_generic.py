# BP-5.1 — The My Weird Prompts Blueprint
# Chapter 5
#
# Excerpted from: modal_app/stages/generate_generic.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

        from pipeline.database.config_loader import get_episode_type_config

        type_config = get_episode_type_config(episode_type)
        if not type_config:
            type_config = _FALLBACK_CONFIGS.get(episode_type)
        if not type_config:
            raise RuntimeError(f"Unknown episode type: {episode_type}")

        # Apply defaults from config
        if hosts is None:
            hosts = type_config.get("default_hosts", ["corn", "herman"])
        min_words = type_config.get("min_script_words", 2000)
        min_segs = type_config.get("min_segments", 10)
        default_img = type_config.get("default_image_prompt")
        pipeline_label = type_config.get("job_id_prefix") or episode_type
        generation_mode = type_config.get(
            "script_generation_mode", "single_call")
        hook_name = type_config.get("pre_script_hook")
        do_herald = type_config.get("prompt_herald", False)
