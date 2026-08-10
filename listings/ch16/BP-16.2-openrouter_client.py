# BP-16.2 — The My Weird Prompts Blueprint
# Chapter 16
#
# Excerpted from: pipeline/llm/openrouter_client.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

# DeepSeek platform pricing — USD per 1M tokens. Verified 2026-06-20
# against https://api-docs.deepseek.com/quick_start/pricing — these
# are the current official rates (the launch "75% off" promo became
# the standing price on 2026-05-31, i.e. 1/4 of the original
# V4-Pro list of 1.74/3.48).
# ...
PRICING: dict[str, dict[str, float]] = {
    "deepseek-v4-flash": {
        "input_miss": 0.14,
        "input_hit": 0.0028,
        "output": 0.28,
    },
    "deepseek-v4-pro": {
        "input_miss": 0.435,
        "input_hit": 0.003625,
        "output": 0.87,
    },
    # ... deepseek-chat and deepseek-reasoner, priced as flash
}
