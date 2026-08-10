# BP-6.1 — The My Weird Prompts Blueprint
# Chapter 6
#
# Excerpted from: pipeline/graph/state.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

class PipelineState(TypedDict, total=False):
    """State that flows through the episode generation graph."""

    # ── Inputs (set by caller before graph invocation) ──
    audio_path: Optional[str]
    # Path to input audio file (None for text-only)
    text_topic: Optional[str]
    # Text topic (for custom episodes, no audio)
    # ...
    enable_review: Optional[bool]
    # Whether to run LLM review pass (default: False; regex
    # cleanup always runs)
    # ...

    # ── Prompt Enhancement Agent outputs ──
    raw_transcript: str
    # Original transcription (before cleanup)
    transcript: str
    # Cleaned-up prompt (after enhancement)
    prompt_questions: Optional[list[str]]
    # Distilled questions the episode should answer
    # ...

    # ── Grounding Agent outputs ──
    search_context: Optional[str]
    # Deep research agent output (web search + URL fetch)
    similar_episodes: Optional[list]
    # RAG results from Pinecone (`episodes` namespace)
    # ...

    # ── Script Writer outputs ──
    script: str
    # Generated podcast script
    script_model_id: str
    # Model ID used

    # ── Review Agent outputs ──
    # script is updated in-place with the reviewed version

    # ── Pipeline metadata ──
    pipeline_info: dict
    # Accumulated info from all stages
