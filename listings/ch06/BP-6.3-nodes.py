# BP-6.3 — The My Weird Prompts Blueprint
# Chapter 6
#
# Excerpted from: pipeline/graph/nodes.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # ── 1. Deep research agent (deepagents) ──
    search_context = None
    print("  [Grounding] Deep research agent...")
    try:
        from ..research.deep_agent import run_deep_research
        search_context = run_deep_research(research_brief)
        # ...
        pipeline_info["agentic_research"] = {
            "enabled": True, "engine": "deepagents",
            "chars": len(search_context or "")}
    except Exception as e:
        print(f"  [Grounding] Deep research failed ({e}),"
              " falling back to simple agentic loop...")
        # Fallback 1: original simple agentic research
        try:
            search_context = _agentic_web_research(research_brief)
            # ...
            pipeline_info["agentic_research"] = {
                "enabled": True, "engine": "simple",
                "fallback_reason": str(e)[:200],
                "chars": len(search_context or "")}
        except Exception as e2:
            print(f"  [Grounding] Simple agentic research also failed"
                  f" ({e2}), trying basic Tavily...")
            # Fallback 2: deterministic Tavily search
            try:
                from ..search.engine import enrich_prompt_with_search
                search_context = enrich_prompt_with_search(research_brief)
                pipeline_info["agentic_research"] = {
                    "enabled": False, "fallback": "tavily",
                    "reason": str(e)[:200]}
            except Exception as e3:
                print(f"  [Grounding] All research methods failed ({e3})")
                pipeline_info["agentic_research"] = {
                    "enabled": False, "reason": str(e)[:200]}
