# BP-10.3 — The My Weird Prompts Blueprint
# Chapter 10
#
# Excerpted from: modal_app/stages/prompt_herald.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # Step 2: Dispatch single TTS segment to GPU worker
    herald_segment = {
        "segment_idx": 9999,  # Won't collide with real segments
        "speaker": HERALD_VOICE_ID,
        "text": summary,
    }
