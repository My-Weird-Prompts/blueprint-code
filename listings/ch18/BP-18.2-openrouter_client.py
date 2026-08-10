# BP-18.2 — The My Weird Prompts Blueprint
# Chapter 18
#
# Excerpted from: pipeline/llm/openrouter_client.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def _is_retryable(err: Exception) -> bool:
    """
    Transient errors worth retrying with backoff.

    Connection/timeout are network blips. RateLimitError (429) and 5xx
    server errors are common under DeepSeek load. 4xx (bad request,
    auth, context length) are NOT retryable — they fail identically
    on retry.
    """
    if isinstance(err, (APIConnectionError, APITimeoutError,
                        RateLimitError)):
        return True
    if isinstance(err, APIStatusError):
        return getattr(err, "status_code", 0) >= 500
    return False


def _create_with_retry(
    client: OpenAI, kwargs: dict, stage: str, retries: int
) -> Any:
    """Call chat.completions.create with exponential backoff on
    transient errors."""
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            return client.chat.completions.create(**kwargs)
        except Exception as e:
            if not _is_retryable(e) or attempt >= retries - 1:
                raise
            last_err = e
            delay = 2 ** (attempt + 1)
            # ... retry log line elided ...
            time.sleep(delay)
    assert last_err is not None
    raise last_err
