# BP-2.3 — The My Weird Prompts Blueprint
# Chapter 2
#
# Excerpted from: pipeline/config/character_cards.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def render_host_backgrounds(host_name: str, co_host_name: str) -> str:
    """
    Render the "Host Backgrounds" section that gets injected into the
    script writer prompt. Returns an empty string if no cards are found —
    callers can include it unconditionally.
    """
    cards: list[str] = []
    for name in (host_name, co_host_name):
        card = load_card(name)
        if card:
            cards.append(card)
    if not cards:
        return ""
    return "## Host Backgrounds\n\n" + "\n\n---\n\n".join(cards)
