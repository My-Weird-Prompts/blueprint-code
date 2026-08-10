# BP-9.1 — The My Weird Prompts Blueprint
# Chapter 9
#
# Excerpted from: pipeline/core/script_parser.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

speaker_pattern = "|".join(re.escape(s) for s in all_speakers)

segments = []
pattern = rf'^({speaker_pattern}):\s*(.+?)(?=^(?:{speaker_pattern}):|\Z)'

matches = re.findall(pattern, script, re.MULTILINE | re.DOTALL)

for speaker, text in matches:
    text = text.strip()
    if text:
        segments.append({
            'speaker': speaker,
            'text': text,
        })
