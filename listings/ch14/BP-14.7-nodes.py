# BP-14.7 — The My Weird Prompts Blueprint
# Chapter 14
#
# Excerpted from: pipeline/graph/nodes.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

        similar_episodes = [
            {
                "slug": h["id"],
                "title": h.get("title", ""),
                "episode_number": h.get("episode_number"),
                "pub_date": h.get("pub_date", ""),
                "category": h.get("category", ""),
                "similarity_score": h.get("score", 0.0),
            }
            for h in raw_hits
            if h.get("score", 0.0) >= 0.5
        ]
