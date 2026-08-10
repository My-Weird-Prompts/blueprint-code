# BP-17.1 — The My Weird Prompts Blueprint
# Chapter 17
#
# Excerpted from: modal_app/stages/finalize.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    min_duration_seconds=600,
    min_file_size_bytes=3 * 1024 * 1024,
    # ...
        if episode_duration_seconds < min_duration_seconds:
            # ...
            print(f"  ERROR: {error_msg}")
            raise RuntimeError(error_msg)
    except Exception as e:
        # ...
        if file_size < min_file_size_bytes:
            raise RuntimeError(
                # ...
            )
        # ...
