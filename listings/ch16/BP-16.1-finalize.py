# BP-16.1 — The My Weird Prompts Blueprint
# Chapter 16
#
# Excerpted from: modal_app/stages/finalize.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    generation_time = time.time() - generation_start_time
    tts_parallel_time = tts_stats.get('parallel_time_seconds', 0)
    tts_num_workers = tts_stats.get('parallel_workers', 1)
    gpu_rate = MODAL_GPU_RATES.get(TTS_GPU, 0.000111)
    tts_gpu_cost = tts_stats.get("cost_usd") or (
        tts_parallel_time * tts_num_workers * gpu_rate
    )
    orchestrator_cost = generation_time * 0.000012
    total_compute_cost = tts_gpu_cost + orchestrator_cost
