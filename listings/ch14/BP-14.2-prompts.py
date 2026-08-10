# BP-14.2 — The My Weird Prompts Blueprint
# Chapter 14
#
# Excerpted from: pipeline/config/prompts.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # Inject character cards as a "Host Backgrounds" section right
    # after "## About Daniel" / "## Handling the Caller's Prompt" so
    # they're context for everything that follows.
    backgrounds = render_host_backgrounds(h, c)
    if backgrounds:
        for marker in ("## Handling Daniel's Prompt",
                       "## Handling the Caller's Prompt"):
            if marker in rendered:
                rendered = rendered.replace(
                    marker, backgrounds + "\n\n" + marker, 1)
                break
        else:
            rendered = rendered + "\n\n" + backgrounds

    return rendered
