# BP-18.1 — The My Weird Prompts Blueprint
# Chapter 18
#
# Excerpted from: pipeline/llm/openrouter_client.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# Upstream retires these aliases on 2026-07-24; resolve them locally so
# stale call sites don't start failing with "Model Not Exist". Reasoner
# maps to flash without implicit thinking — callers wanting think mode
# pass thinking=True explicitly.
_ALIAS_MAP: dict[str, str] = {
    "deepseek-chat": "deepseek-v4-flash",
    "deepseek-reasoner": "deepseek-v4-flash",
}


def _normalize_model(model: str) -> str:
    """
    Normalize incoming model IDs to DeepSeek platform slugs.

    Accepts OpenRouter-style `deepseek/<model>` and strips the provider
    prefix, then resolves deprecated aliases to their current slug.
    Non-DeepSeek IDs are passed through with a warning — DeepSeek
    platform will reject them, which surfaces clearly in logs.
    """
    if model.startswith("deepseek/"):
        model = model.split("/", 1)[1]
    elif "/" in model:
        print(f"  [DeepSeek] Non-DeepSeek model '{model}' cannot be routed "
              f"through direct platform — request will fail")
        return model

    return _ALIAS_MAP.get(model, model)
