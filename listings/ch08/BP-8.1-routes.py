# BP-8.1 — The My Weird Prompts Blueprint
# Chapter 8
#
# Excerpted from: pipeline/config/routes.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

SCRIPT_STAGES = {
    "script_generation", "debate", "panel", "roundtable",
    "sitrep", "experiment", "host_update",
    "reader_questions", "docs_walkthrough", "conspiracy",
    "model_spotlight",
}

# ...

def get_model(stage: str, route: str = None) -> str:
    # ...
    if stage in SCRIPT_STAGES:
        return get_script_model()[0]

    route = route or DEFAULT_ROUTE
    # ...
    role = STAGE_ROLES.get(stage, stage)
    route_config = ROUTES[route]
    # ...
    return route_config[role]
