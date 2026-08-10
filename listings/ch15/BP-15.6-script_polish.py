# BP-15.6 — The My Weird Prompts Blueprint
# Chapter 15
#
# Excerpted from: pipeline/core/script_polish.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

    # Clean up deletion debris — orphan em-dashes, doubled spaces, floating
    # punctuation, collapsed stubs — on modified lines only.
    for i in modified:
        ln = lines[i]
        # ...
        m = re.match(r"^(\w[\w \-']*:\s+)(.*)$", ln)
        if m:
            speaker, dialogue = m.group(1), m.group(2)
            # Drop sentences that collapsed to 1-2 words after a strip
            # (e.g. "This is." left by a "meta" removal) — but never drop
            # a sentence carrying a quote mark: it may hold the closing
            # quote of the previous sentence, and deleting it fuses the
            # neighbours.
            kept = [s for s in _split_sentences(dialogue)
                    if len(re.findall(r"\w+", s)) >= 3
                    or '"' in s or "“" in s or "”" in s]
