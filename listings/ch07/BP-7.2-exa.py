# BP-7.2 — The My Weird Prompts Blueprint
# Chapter 7
#
# Excerpted from: pipeline/search/exa.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # Hour-level freshness (Exa's killer feature)
    if max_age_hours is not None:
        payload["contents"]["maxAgeHours"] = max_age_hours
    elif days:
        # Convert days to startPublishedDate for Exa
        from datetime import timedelta
        start = datetime.now(timezone.utc) - timedelta(days=days)
        payload["startPublishedDate"] = start.strftime(
            "%Y-%m-%dT%H:%M:%S.000Z"
        )

# ...

def search_realtime(
    query: str,
    max_results: int = 5,
    max_age_hours: int = 3,
) -> dict:
    # ...
    return search_web(
        query=query,
        max_results=max_results,
        search_depth="auto",
        max_age_hours=max_age_hours,
        category="news",
    )
