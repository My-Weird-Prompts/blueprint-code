# BP-15.7 — The My Weird Prompts Blueprint
# Chapter 15
#
# Excerpted from: pipeline/audio/tts_pronunciation.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Whole-token, case-insensitive replacements for genuine mispronunciations.
# Key: token as it appears in the script (matched on word boundaries).
# Value: respelling Chatterbox reads correctly.
# Example: {"GIF": "jiff", "kubectl": "cube control"}
# Empty by default — do not add speculative entries.
PRONUNCIATION_OVERRIDES: dict[str, str] = {}
