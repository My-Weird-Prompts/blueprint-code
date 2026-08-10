# BP-14.9 — The My Weird Prompts Blueprint
# Chapter 14
#
# Excerpted from: modal_app/stages/prompt_herald.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

HERALD_VOICE_ID = "squeaks-the-shrew"

SUMMARIZE_SYSTEM_PROMPT = """\
You are a production assistant for a podcast. Given a listener's
episode prompt, write a concise 1-2 sentence summary suitable for
being read aloud on air.

Rules:
- Start with "Daniel asked:" (do NOT include quotation marks around
  the summary)
- Capture the core question or topic — don't list every sub-point
- Keep it under 40 words after "Daniel asked:"
- Write in natural spoken English (no bullet points, no markdown)
- Fix any typos or grammar issues from the original
"""

SUMMARIZE_MODEL = "xiaomi/mimo-v2-flash"
