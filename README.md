# The My Weird Prompts Blueprint — code companion

This repository contains the code listings printed in ***The My Weird Prompts Blueprint*** by
Hilbert Flumingtop, a book about how the *My Weird Prompts* podcast is actually
produced.

It exists so that the code references in the book resolve to something real.
Every listing in the book carries a reference like `[BP-8.3 -> pipeline/core/script_generation.py]`;
this repository is where you look it up. Start with **[INDEX.md](INDEX.md)**.

## What this is

- The excerpts exactly as printed, one file per listing, organised by chapter.
- Each file records which chapter it appears in, which file in the production
  system it was taken from, and the date of the system snapshot it reflects.

## What this is not

- **Not the pipeline.** The production system is a private repository. This is
  the printed excerpts and nothing else.
- **Not runnable.** Listings are excerpts. They have had surrounding code
  elided (marked `...`) and have been reformatted to fit a 76-column measure so
  that nothing wraps on the page. They are for reading alongside the book.
- **Not maintained as software.** These files are a snapshot taken on
  2026-08-10. The live system has moved on since; the book says so,
  and so does this.

## How it is produced

Generated from the book manuscript by `scripts/export-companion.py`, never
edited by hand. The book and this repository therefore cannot drift apart — if a
listing changes in the book, it changes here on the next export.

## Contents

77 listings across 17 chapters.

## Licence and credit

Code is from the *My Weird Prompts* production system, copyright
Daniel Rosehill. Reproduced here as the companion to the book.

The podcast: https://myweirdprompts.com
