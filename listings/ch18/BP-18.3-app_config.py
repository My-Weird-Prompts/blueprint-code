# BP-18.3 — The My Weird Prompts Blueprint
# Chapter 18
#
# Excerpted from: modal_app/app_config.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

GPU_PROVIDER = os.environ.get(
    "GPU_PROVIDER", "modal" if MODAL_ENABLED else "runpod"
).strip().lower()

GPU_RATES = {
    "modal": {
        "T4": 0.000164, "L4": 0.000222, "A10G": 0.000306,
        "L40S": 0.000542, "A100": 0.000583, "A100-80GB": 0.000694,
        "H100": 0.001097, "H200": 0.001261, "B200": 0.001736,
    },
    "runpod": {"A4000": 0.000111, "L4": 0.000133, "4090": 0.000214},
}
