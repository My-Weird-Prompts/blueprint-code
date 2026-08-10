# BP-9.3 — The My Weird Prompts Blueprint
# Chapter 9
#
# Excerpted from: pipeline/tts/chatterbox.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # 1. Check Modal volume (primary source — preloaded by orchestrator)
    volume_path = VOLUME_CONDITIONALS_DIR / f"{voice_name}_conds.pt"
    if volume_path.exists() and volume_path.stat().st_size > 1000:
        print(f"  Loading conditionals from volume for {voice_name}")
        try:
            conds = Conditionals.load(volume_path, map_location=device)
            _cached_conditionals[voice_name] = conds
            return conds
        except Exception as e:
            # ...
            # Remove corrupt file so R2 download can replace it
            volume_path.unlink(missing_ok=True)

    # ...

    # 3. Download from R2 (fallback — normally orchestrator preloads these)
    url = _get_voice_conditionals_urls().get(voice_name)
