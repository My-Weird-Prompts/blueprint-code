# BP-3.1 — The My Weird Prompts Blueprint
# Chapter 3
#
# Excerpted from: modal_app/stages/generate_episode.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Validate script length before burning GPU compute on TTS
# Use word count ranges from EpisodePlan to set a meaningful floor,
# not a static 2000-word constant that lets 15-min scripts through.
_length_floors = {
    10: 700, 15: 1800, 20: 2500, 25: 3000, 30: 3800,
    35: 4800, 40: 5600, 56: 7500, 60: 8000, 90: 12000,
}
_planner_length = (pipeline_info or {}).get(
    "planning", {}).get("target_length")
_effective_length = _planner_length or episode_length or 30
MIN_SCRIPT_WORDS = _length_floors.get(
    _effective_length,
    _length_floors[min(_length_floors,
                       key=lambda k: abs(k - _effective_length))]
)
if script_word_count < MIN_SCRIPT_WORDS:
    raise RuntimeError(
        # ...
    )
