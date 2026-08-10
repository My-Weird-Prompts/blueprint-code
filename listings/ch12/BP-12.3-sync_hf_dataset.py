# BP-12.3 — The My Weird Prompts Blueprint
# Chapter 12
#
# Excerpted from: pipeline/scripts/sync_hf_dataset.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Fields to export (order matters for readability)
# PUBLIC fields only — never export prompt, prompt_summary,
# prompt_transcript, context, response, show_notes, or submission
# (may contain PII or private host instructions), nor
# podcast_audio_url (R2 infrastructure URL).
EXPORT_FIELDS = [
    "episode_number",
    "season",
    "title",
    "slug",
    "pub_date",
    # ...
]
