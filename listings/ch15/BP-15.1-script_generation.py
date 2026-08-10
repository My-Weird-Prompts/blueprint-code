# BP-15.1 — The My Weird Prompts Blueprint
# Chapter 15
#
# Excerpted from: pipeline/core/script_generation.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# ...
# ⚠️ DO NOT RAISE THIS TO CHASE LEXICAL VARIETY. On 2026-06-21 it was
# bumped to 1.2 and the output collapsed into GPT-1-era word-salad —
# incoherent token runs at turn starts, corrupted speaker names
# ("CORAN"), spilled scaffolding. ~11 of 15 episodes degenerated
# before it was reverted. v4-pro's stable band is FAR narrower than
# DeepSeek's general "creative ceiling ~1.5" guidance. Pursue variety
# at the prompt level + the deterministic tic stripper, never here.
# See planning/decisions/
#   046-revert-script-temperature-and-single-shot-regression.md
SCRIPT_TEMPERATURE: float = 0.7
