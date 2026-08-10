# BP-6.4 — The My Weird Prompts Blueprint
# Chapter 6
#
# Excerpted from: pipeline/graph/nodes.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def extract_memories_node(state: PipelineState) -> dict:
    """
    Lightweight LLM pass over the final script that extracts durable
    character/entity memories and writes them to the MemoryStore.

    Fail-open: any failure here is non-fatal and pipeline still completes.
    """
    print("\n" + "=" * 60)
    print("MEMORY EXTRACTION")
    print("=" * 60)

    script = state.get("script") or ""
    pipeline_info = state.get("pipeline_info", {})

    if len(script.strip()) < 200:
        print("  [Memory Extract] script too short, skipping")
        pipeline_info["memory_extract"] = {
            "enabled": False, "reason": "script_too_short"}
        return {"pipeline_info": pipeline_info}

    try:
        from ..memory.extraction import extract_memories
        written = extract_memories(script=script)
        pipeline_info["memory_extract"] = {
            "enabled": True,
            "memories_written": len(written),
            "namespaces": sorted({m.namespace for m in written}),
        }
    except Exception as e:
        print(f"  [Memory Extract] failed (non-fatal): {e}")
        pipeline_info["memory_extract"] = {
            "enabled": False, "reason": str(e)[:200]}

    return {"pipeline_info": pipeline_info}
