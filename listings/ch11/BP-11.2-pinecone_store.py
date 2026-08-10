# BP-11.2 — The My Weird Prompts Blueprint
# Chapter 11
#
# Excerpted from: pipeline/memory/pinecone_store.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Auto-supersession threshold for gemini-embedding-2-preview at 768d.
# Gemini cosine scores are far more spread out than llama-text-embed-v2
# (the previous backend), so the threshold is higher. Provisional value —
# tune from supersession logs once we have real data on this model.
SUPERSEDE_SIMILARITY = 0.75
