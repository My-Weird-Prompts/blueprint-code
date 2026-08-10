# BP-15.5 — The My Weird Prompts Blueprint
# Chapter 15
#
# Excerpted from: pipeline/core/script_polish.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Measured across three consecutive episodes (2026-07-23), 43-58% of all
# turns opened with a conjunction. It's the tic that replaced the
# sycophantic opener: the system prompt banned "exactly/absolutely" and
# offered conjunction-led continuations as the example alternatives, and
# the model took those examples as a template.
# ...
_CAPPABLE_OPENERS = r"(?:And|So)"

# Share of turns permitted to open with a coordinating conjunction.
_CONJUNCTION_OPENER_RATIO = 0.18
_CONJUNCTION_OPENER_FLOOR = 2

# Leave very short turns alone — they're usually intentional reactive
# beats ("And that's the problem.") where the opener is load-bearing.
_MIN_WORDS_AFTER_STRIP = 4
