# BP-14.3 — The My Weird Prompts Blueprint
# Chapter 14
#
# Excerpted from: pipeline/memory/retrieval.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Per-namespace caps — keep token budget tight.
HOST_TOP_K = 4
PERSON_LIST_LIMIT = 6
SHOW_LIST_LIMIT = 8

# Authored character lore (decision 042). Seeded into `{host}_lore`
# namespaces by pipeline/scripts/seed_lore_memories.py; retrieved
# semantically here so only topically-relevant canon enters the
# prompt. gemini-768 scores are compressed — unrelated queries still
# land ~0.47-0.50, the on-topic entry ~0.60-0.76 — so the floor sits
# at 0.60 to inject canon only on a real match (calibrated against
# the 12 seed entries 2026-06-20; re-check if lore grows).
LORE_TOP_K = 3
LORE_MIN_SCORE = 0.60
