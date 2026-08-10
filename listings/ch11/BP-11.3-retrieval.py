# BP-11.3 — The My Weird Prompts Blueprint
# Chapter 11
#
# Excerpted from: pipeline/memory/retrieval.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # Hosts — authored lore (canon) + emergent takes, both topic-relevant.
    if transcript:
        for ns in HOST_NAMESPACES:
            # Authored canon first so it takes priority over noisier
            # emergent memory.
            try:
                lore_hits = store.search(f"{ns}_lore", transcript,
                                         top_k=LORE_TOP_K)
                lore_hits = [m for m in lore_hits
                             if (m.score or 0.0) >= LORE_MIN_SCORE]
            # ...
            # Emergent takes extracted from past episodes.
            try:
                hits = store.search(ns, transcript, top_k=HOST_TOP_K)
                if not hits:
                    continue
