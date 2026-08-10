# BP-4.2 — The My Weird Prompts Blueprint
# Chapter 4
#
# Excerpted from: modal_app/stages/attachments.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp",
                    ".heic", ".heif"}
TEXT_EXTENSIONS = {".txt", ".md", ".json", ".typ", ".html", ".xml",
                   ".yaml", ".yml"}
CSV_EXTENSIONS = {".csv", ".tsv"}
PDF_EXTENSIONS = {".pdf"}

# 200K chars ≈ 50K tokens — well within context limits of all
# pipeline models
DEFAULT_MAX_TEXT_CHARS = 200_000

# ...

    ext = att_path.suffix.lower()

    if ext in IMAGE_EXTENSIONS:
        image_paths.append(att_path)
        print(f"  -> Image attachment (multimodal input)")

    elif ext in PDF_EXTENSIONS:
        text = _extract_pdf_text(att_path, max_chars=max_text_chars)
        if text:
            text_parts.append(f"[PDF: {att_filename}]\n\n{text}")

# ...

    else:
        # Try reading as text for unknown extensions
        try:
            text = att_path.read_text(encoding="utf-8")[:max_text_chars]
            if text and len(text) > 20:
                text_parts.append(f"[File: {att_filename}]\n\n{text}")
