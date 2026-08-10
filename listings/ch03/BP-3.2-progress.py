# BP-3.2 — The My Weird Prompts Blueprint
# Chapter 3
#
# Excerpted from: modal_app/stages/progress.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

stages = [
    "transcription",
    "metadata",
    "cover_art",
    "tts",
    "assembly",
    "publish",
]
stage_idx = stages.index(stage) if stage in stages else 0
stage_weight = 100 / len(stages)
overall = int(
    stage_idx * stage_weight + (current / max(total, 1)) * stage_weight
)
