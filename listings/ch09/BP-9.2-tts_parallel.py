# BP-9.2 — The My Weird Prompts Blueprint
# Chapter 9
#
# Excerpted from: modal_app/stages/tts_parallel.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

if MODAL_ENABLED:
    @app.function(
        image=pipeline_image,
        secrets=[secrets],
        volumes={"/working": volume},
        gpu=TTS_GPU,
        timeout=10800,  # ...
        max_containers=6,
    )
    def tts_worker(batch: list[dict], output_dir: str) -> list[dict]:
        # ...
        model = get_chatterbox_model()
        voices_needed = set(
            resolve_speaker_voice(seg["speaker"]) for seg in batch)
        # ...

# ...

    batch_size = max(1, len(segment_data) // num_workers)
    batches = [segment_data[i:i + batch_size]
               for i in range(0, len(segment_data), batch_size)]
    while len(batches) > num_workers:
        batches[-2].extend(batches[-1])
        batches.pop()
