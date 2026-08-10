# BP-7.1 — The My Weird Prompts Blueprint
# Chapter 7
#
# Excerpted from: pipeline/research/tools.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    {
        "type": "function",
        "function": {
            "name": "search_open_news",
            "description": (
                "Search recent news coverage across ~100,000 outlets "
                "worldwide via the open GDELT index. Independent of "
                "the main search engine — use it as a second, "
                "cross-checking source for any topic with a news "
                "angle. Returns headlines with outlet names and "
                "timestamps from a hard time window (real publish "
                "dates, multiple publishers). Follow up with "
                "fetch_url on the most relevant articles for full "
                "content."
            ),
            "parameters": {
                # ...
            },
        },
    },
