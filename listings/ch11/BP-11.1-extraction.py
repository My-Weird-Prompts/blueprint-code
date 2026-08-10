# BP-11.1 — The My Weird Prompts Blueprint
# Chapter 11
#
# Excerpted from: pipeline/memory/extraction.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# On-air episode-count claims must never become memories: whatever
# number the hosts said gets fed back into future prompts and freezes
# them at a stale count. The extraction prompt forbids these, but the
# model writes them anyway — enforce in code. Matches digit and
# spelled-out counts.
_EPISODE_COUNT_CLAIM = re.compile(
    r"(episode\s+(number\s+)?#?[\d,]{2,}"
    # "Episode 202", "episode 2,144"
    r"|[\d,]{2,}\+?\s+(\w+\s+){0,2}episodes"
    # "2,144 episodes", "300 published episodes"
    r"|(hundred|thousand)[\w\s,-]{0,25}\bepisodes?"
    # "two hundred episodes", "two hundredth episode"
    r"|episodes?\b[\w\s,-]{0,25}\b(hundred|thousand|[\d,]{3,}))",
    re.IGNORECASE,
)
