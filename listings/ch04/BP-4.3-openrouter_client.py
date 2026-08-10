# BP-4.3 — The My Weird Prompts Blueprint
# Chapter 4
#
# Excerpted from: pipeline/llm/openrouter_client.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def call_llm_with_images(
    prompt: str,
    image_paths: list,
    model: str,
    # ...
) -> str:
    """
    Vision calls are not supported on DeepSeek platform — always falls
    back to text-only with a warning if images are provided.

    Previous OpenRouter era supported Claude/Gemini/GPT-4o vision here;
    that path is gone. For image-bearing prompts, extract text/OCR
    upstream or route through a dedicated vision provider.
    """
    _ = Path  # retained for import compatibility with earlier revisions

    if image_paths:
        print(f"  [DeepSeek] Vision not supported on direct platform — "
          f"dropping {len(image_paths)} image(s) and processing text-only")
    # ...
