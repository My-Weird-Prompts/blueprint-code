# BP-5.4 — The My Weird Prompts Blueprint
# Chapter 5
#
# Excerpted from: modal_app/stages/generate_from_script.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

"""
Manual script pipeline — skip transcription/generation, go straight to TTS.

Used when a pre-written script is provided directly.
"""
# ...
@app.function(
    image=pipeline_image,
    secrets=all_generation_secrets,
    volumes={"/working": volume},
    timeout=21600,  # 6 hours — generous for long scripts;
                    # prevents premature kills
    retries=0,
    max_containers=3,
)
def generate_episode_from_script(
    script: str,
    job_id: str = None,
    metadata_overrides: dict = None,
    prompt_transcript: str = None,
) -> dict:
