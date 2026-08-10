# BP-13.12 — The My Weird Prompts Blueprint
# Chapter 13
#
# Excerpted from: pipeline/config/prompts.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# (weight, instruction). His species is canon and almost never
# mentioned; a listener who has heard ten episodes should be able to
# catch it once and wonder whether they imagined it. Keep the skip
# weight dominant.
_HILBERT_SPECIES_BEATS = [
    (4, "Do not raise it at all this episode."),
    (1, "Once, and only once, let being an anteater surface inside a "
        "sentence that is about something else [...]"),
]


def _pick_hilbert_species_beat() -> str:
    import random
    weights = [w for w, _ in _HILBERT_SPECIES_BEATS]
    return random.choices(
        [s for _, s in _HILBERT_SPECIES_BEATS], weights=weights, k=1
    )[0]
