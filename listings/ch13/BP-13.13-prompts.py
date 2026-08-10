# BP-13.13 — The My Weird Prompts Blueprint
# Chapter 13
#
# Excerpted from: pipeline/config/prompts.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    try:
        rendered = template.format(**fmt_kwargs)
    except KeyError:
        # Older templates (e.g. organic v2.0) lack the new placeholders.
        # Fall back to the legacy minimal kwarg set.
        rendered = template.format(
            podcast_name=PODCAST_NAME,
            podcast_subtitle=PODCAST_SUBTITLE,
            producer_name=PRODUCER_NAME,
            host_name=h,
            co_host_name=c,
        )
