# BP-17.5 — The My Weird Prompts Blueprint
# Chapter 17
#
# Excerpted from: pipeline/generators/episode_recovery.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    manifest = {
        "recovery_id": recovery_id,
        # ...
        "recovery_instructions": (
            "To recover this episode:\n"
            "1. Download the audio file and cover art from this recovery "
            "folder\n"
            "2. Use the metadata to manually create a blog post\n"
            "3. Run: modal run modal_app/recording_app.py --recover "
            "<recovery_id>"
        ),
    }
