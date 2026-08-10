# BP-6.2 — The My Weird Prompts Blueprint
# Chapter 6
#
# Excerpted from: pipeline/graph/pipeline.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def build_pipeline() -> StateGraph:
    """
    Build and compile the episode generation graph.

    Graph:
        START → prompt_enhancement → grounding → script_writer → review →
                extract_memories → END

    Returns:
        Compiled LangGraph graph ready for invocation.
    """
    graph = StateGraph(PipelineState)

    # Add nodes
    graph.add_node("prompt_enhancement", prompt_enhancement)
    graph.add_node("grounding", grounding)
    graph.add_node("script_writer", script_writer)
    graph.add_node("review", review)
    graph.add_node("extract_memories", extract_memories_node)

    # Wire edges — linear chain
    graph.add_edge(START, "prompt_enhancement")
    graph.add_edge("prompt_enhancement", "grounding")
    graph.add_edge("grounding", "script_writer")
    graph.add_edge("script_writer", "review")
    graph.add_edge("review", "extract_memories")
    graph.add_edge("extract_memories", END)

    return graph.compile()
