# ==============================================================================
# Makefile for "From Surface to Core" dissertation
#
# Two kinds of targets:
#
#   1. Figure targets -- run each chapter's Figures/run_all_figures.py (or,
#      for chapters that don't have that orchestrator yet, every fig_*.py
#      directly) to (re)populate Figures/generated/ and the derived-value
#      caches in Figures/data/. Nothing under generated/ is tracked in git
#      (see .gitignore) -- it's always reproducible from source/ + data/ +
#      the scripts, which is the whole point of the split.
#
#   2. LaTeX targets -- compile the full dissertation, or a single chapter's
#      standalone journal-draft manuscript, via latexmk (handles the
#      pdflatex -> biber -> pdflatex -> pdflatex cycle automatically; no
#      need to chain those by hand).
#
# Usage:
#   make figures          # regenerate every chapter's figures/value caches
#   make figures-ch1      # regenerate just Chapter 1's
#   make thesis           # build dissertation.pdf from whatever is
#                          #   currently in each chapter's Figures/generated/
#                          #   (does NOT rerun any python -- fast, use this
#                          #   for ordinary text/equation edits)
#   make figures-ch4       # (likewise ch2..ch5; ch4 and ch5 use their own run_all_figures.py)
#   make listings          # run + cache scripts shown as code listings (Ch4)
#   make benchmarks        # RERUN the Ch4 timing benchmarks (hours; machine-specific)
#   make all               # figures, listings, then thesis -- the "fresh clone" build
#   make chapter1           # standalone Chapter 1 manuscript (TubeMethodPaper.pdf)
#   make chapter2            # standalone Chapter 2 manuscript (GoethitePaper.pdf + GoethitePaper_SI.pdf)
#   make clean                # remove LaTeX aux/intermediate files
#   make clean-figures         # remove all Figures/generated/ output (Ch1-5, A); hand-provided
#                              #   and measured inputs live in Figures/source/ and are never touched
#   make distclean               # clean + clean-figures
#
# Note: this needs a full TeX Live/MacTeX/MiKTeX install with latexmk and
# biber on PATH. All filesystem/orchestration logic below is delegated to
# Python (tools/run_chapter_figures.py, and inline `python -c` for
# clean-figures) rather than shell utilities like rm/[ -f ]/for, because
# native Windows `make` (e.g. the one bundled in a conda env, run from
# PowerShell) invokes cmd.exe as its shell, not a POSIX shell -- so rm,
# test, and POSIX for-loops all fail there with "CreateProcess ... failed".
# Python is portable across Windows/macOS/Linux and already a hard
# dependency of this repo, so it's the common denominator instead.
# ==============================================================================

PYTHON ?= python3
LATEXMK ?= latexmk
LATEXMK_FLAGS := -pdf -interaction=nonstopmode

# Chapters with a figure-generation pipeline under Chapter<N>/Figures/.
# Add a chapter's number here once its pipeline is wired up the same way
# (Figures/{source,generated,data}/ + fig_*.py scripts). Verified for 1-3
# as of this writing; Chapter 4 (DustMAP), Chapter 5 (nGibbs), and
# Chapter A (Draaikraal -- mostly field photos, may never need a real
# pipeline) haven't been confirmed to follow this layout yet.
# Chapters 4 (nGibbs; needs the torch/ngibbs/petthermotools environment, so run as
# `make figures-ch4 PYTHON=<path to that python>`) and 5 (Draaikraal; needs python-docx
# and the source photos) have run_all_figures.py orchestrators with explicit script lists.
# ChapterA has no figure scripts, so it is only in CLEAN_CHAPTERS.
FIGURE_CHAPTERS := 1 2 3 4 5
CLEAN_CHAPTERS := $(FIGURE_CHAPTERS) A

# figures-ch1 ... figures-ch5 are deliberately NOT listed here,
# even though they're conceptually phony too: they only exist via the
# figures-ch% PATTERN rule below, and GNU Make will not fall back to
# implicit/pattern-rule search for a name that already appears as a
# .PHONY prerequisite (that mention alone counts as "an explicit rule
# with no recipe", which wins over pattern matching) -- so declaring them
# phony here silently made "make figures" print "Nothing to be done"
# instead of running anything. They still behave correctly as phony in
# practice without the declaration: nothing ever creates a file actually
# named figures-ch1/2/3, so make always finds them "missing" and reruns
# their recipe regardless.
.PHONY: all thesis figures listings benchmarks clean clean-figures distclean photo-supplement \
        chapter1 chapter2 dissertation.pdf \
        Chapter1/Writing/TubeMethodPaper.pdf Chapter2/Writing/GoethitePaper.pdf chapter5_photo_supplement.pdf

all: figures listings thesis

# --- Figures ------------------------------------------------------------------

figures: $(foreach n,$(FIGURE_CHAPTERS),figures-ch$(n))

# Delegates to tools/run_chapter_figures.py (see that file for why): it
# prefers Chapter<N>/Figures/run_all_figures.py when present (Chapter 2's
# encodes real ordering dependencies between scripts that must be
# respected) and falls back to running every fig_*.py directly otherwise
# (currently Chapter 3, which has no orchestrator yet).
figures-ch%:
	$(PYTHON) tools/run_chapter_figures.py Chapter$*

# Scripts reproduced verbatim in the thesis (\lstinputlisting) whose printed
# output and figures sit under the code. run_cached_listing.py caches each to
# Chapter4/Figures/generated/<stem>/ and skips the rerun while the script's
# source hash is unchanged, so this is cheap to call every time. Needs the
# environment with petthermotools/nGibbs (PYTHON=... make listings).
LISTING_SCRIPTS := nGibbsPhaseDiagram.py nGibbsEarthMantle.py

listings:
	cd Chapter4/Figures && $(PYTHON) run_cached_listing.py $(LISTING_SCRIPTS)

# Re-measure the Ch4 timings (overwrites the CSVs in Chapter4/Figures/source/laptop_performance/
# that `make figures-ch4` only re-plots; they are measurements, so they live in source/, not
# generated/). NOT part of `all`: takes hours and the numbers depend on the machine, so run it
# deliberately, on the machine the thesis quotes. The desktop CSVs live in
# Chapter4/Figures/source/desktop_performance/ and are copied there by hand.
# benchmark_hefesto.sh (bash, wraps the HeFESTo binary) is run by hand for the same reason.
benchmarks:
	cd Chapter4/Figures && $(PYTHON) performance_benchmarking.py
	cd Chapter4/Figures && $(PYTHON) benchmark_ptt_vs_ngibbs.py

# --- LaTeX ----------------------------------------------------------------------

thesis: dissertation.pdf

# .PHONY (declared above), not a real prerequisite list, because
# dissertation.tex \input{}s ~10 chapter-level files, each of which in
# turn \input{}s dozens more (chapter bodies, abstracts, derived-value
# macro files, tables, SI documents...). Enumerating that whole tree by
# hand here would be both impractical and guaranteed to drift out of
# date as chapters change. latexmk already solves exactly this problem
# properly: it tracks every file it actually reads via its own
# .fdb_latexmk database from the previous run, and only redoes the
# passes that are actually needed -- so letting it run every time and
# decide for itself is both correct and still fast when nothing changed.
# Without .PHONY here, Make's own (necessarily incomplete) up-to-date
# check silently skipped real rebuilds -- e.g. editing a chapter body
# .tex file with no change to dissertation.tex itself left "make thesis"
# quietly serving a stale PDF with no warning that anything was wrong.
dissertation.pdf:
	$(LATEXMK) $(LATEXMK_FLAGS) dissertation.tex

chapter1: Chapter1/Writing/TubeMethodPaper.pdf

# Same reasoning as dissertation.pdf above.
Chapter1/Writing/TubeMethodPaper.pdf:
	cd Chapter1/Writing && $(LATEXMK) $(LATEXMK_FLAGS) TubeMethodPaper.tex

chapter2: Chapter2/Writing/GoethitePaper.pdf

# Same reasoning as dissertation.pdf above.
# (was chapter2goethite.tex, archived 2026-11-06 to Chapter2/Writing/archive/)
Chapter2/Writing/GoethitePaper.pdf:
	cd Chapter2/Writing && $(LATEXMK) $(LATEXMK_FLAGS) GoethitePaper.tex GoethitePaper_SI.tex

photo-supplement: chapter5_photo_supplement.pdf

# Chapter 5 supplementary photo album (field photos not reproduced in the
# thesis). Built from the repository root, like dissertation.tex, because it
# \input{}s the shared preamble and Chapter5/Writing/ files by root-relative path.
chapter5_photo_supplement.pdf:
	$(LATEXMK) $(LATEXMK_FLAGS) -jobname=chapter5_photo_supplement Chapter5/chapter5_photo_supplement.tex

# --- Cleanup ----------------------------------------------------------------------

clean:
	$(LATEXMK) -c dissertation.tex
	-$(LATEXMK) -c -jobname=chapter5_photo_supplement Chapter5/chapter5_photo_supplement.tex
	-cd Chapter1/Writing && $(LATEXMK) -c TubeMethodPaper.tex SI.tex
	-cd Chapter2/Writing && $(LATEXMK) -c GoethitePaper.tex GoethitePaper_SI.tex

# Portable delete via tools/clean_generated.py instead of `rm -rf` (see header note).
# Safe to wipe wholesale: generated/ holds only script output; everything a script reads
# that it cannot recreate (benchmark timings, affinity_transect.csv, ...) is in source/.
clean-figures:
	$(PYTHON) tools/clean_generated.py $(CLEAN_CHAPTERS)

distclean: clean clean-figures
