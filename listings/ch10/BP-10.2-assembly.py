# BP-10.2 — The My Weird Prompts Blueprint
# Chapter 10
#
# Excerpted from: pipeline/audio/assembly.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

        filter_chain = (
            f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11,"
            f"afade=t=in:st=0:d=1.0,"
            f"afade=t=out:st={fade_out_start:.3f}:d=1.5,"
            f"aresample=192000,"
            f"aformat=channel_layouts=mono,"
            f"alimiter=limit={limiter_limit}:attack=5:release=50:asc=1,"
            f"aresample={AUDIO_SAMPLE_RATE}"
        )
