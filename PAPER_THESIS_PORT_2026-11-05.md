# Paper -> thesis port, 2026-11-05 (Chapters 1 and 2)

## What changed
- `Chapter1/chapter1.tex`: body is now `\input{Chapter1/Writing/TubeMethodPaper_body}` (the abstract was already shared with the paper).
- `Chapter1/chapter1_SI.tex`: now inputs `Chapter1/Writing/chapter1_SI_merged.tex` (new file).
- `Chapter2/chapter2.tex`: abstract is now `GoethitePaper_abstract`, body is now `GoethitePaper_body`. The macro inputs are unchanged and are still needed.
- `Chapter2/chapter2_SI.tex`: now inputs `Chapter2/Writing/chapter2_SI_merged.tex` (new file).
- The four wrappers were backed up as `*.pre_paperswap_20261105`. No other existing file was changed: the old chapter bodies and SIs are untouched.

## How the merged SIs are built
Each merged SI contains **every line of the paper SI, in its original order**. Thesis-only blocks are inserted between those lines and copied verbatim from `chapterN_body.tex` / `chapterN_SI_body.tex`. Each moved block is bracketed by `% >>> thesis-only content moved verbatim from <file>, lines a-b` / `% <<<` comments. A script checked every line against its source. The only differences are:
- **New headings (mine):**
  - Ch1: "Simulated and Measured Effects of Permeation Lag". "Errors related to violation of the steady state..." was promoted from \subsection to \section.
  - Ch2: "Temperature Records", "Final Step Furnace Measurement" (labelled `sec:ch2-si-finalstep`, which the paper body already refs), "Bounding-Method Step-Heat Dataset", and "Supplementary Background and Figures" with 3 subsections.
- **\ref keys remapped to the paper's equivalent labels:**
  - Ch1: eq:eqn1->eq:permodeK, eq:eqn2->eq:decay, eq:3->eq:geomfactor, eq:s1-1->eq:s1-4 (approximate: s1-1 was the plain Fick's-law J=-D dphi/dx).
  - Ch2: fig:ch2-sem-control-vacuum->fig:ch2-sem, and the Ch1 numerical-model section label.
- **Ch1 label fix:** the duplicate `\label{eq:s4-3}` in the moved derivation was replaced by a comment.
- **Ch1 paper SI path fix:** the paper SI's `\input{paper_insitu_lambda_table}` was given its thesis path.

## Selection rule used
- **Ported:** a chapter paragraph, figure, table, equation or section with no derived version in the paper.
- **Also ported:** material the paper explicitly defers to the thesis (`\citep{thyer2026thesis}`) or to a missing SI section.
- **Not ported (paper wins):** a paragraph the paper keeps in shortened or edited form. Also not ported: material whose point survives in the paper only as a condensed clause or sentence. The second category is listed at the bottom so you can override it.

## Ported: Chapter 1 (into chapter1_SI_merged.tex)
From chapter1_body.tex:
- Figs `fig:durango-stepheat-lag-simulation`, `fig:durango-stepwise-yields` (cited by the paper as a "supplementary Fig." but missing from the paper SI), `fig:simulated-arrhenius-lag-artifact`, and Table `tab:heating-schedule`. These are in the new section "Simulated and Measured Effects of Permeation Lag".
- Fig `fig:diffusive-profile-reequilibration-time` (in the Errors section).
- Fig `fig:long-step-relative-uncertainty` (Bounding section).
- The one-line paragraph "Permeabilities were calculated for the empty ampoule experiments by solving Eq. permsol for K" (Literature comparison section).
- The paragraph "We fit individual step yields rather than cumulative yields..." (In-situ lambda section).
- Table `tab:apatite-stepheat`: the full encapsulated Durango step-heat data, at the end of the Data Tables section.

From chapter1_SI_body.tex:
- Eq. `eq:s1-7` (solving for K) and the paragraph on how permeability is usually measured. These go in the "Relating the Rate Constant..." section.
- The whole section "Diffusive Steady State Concentration Profiles in Cylindrical Membranes". It covers the tau_D/tau_P analysis, volume-ratio results, 5 figures, and the full steady-state profile and glass-inventory derivation (eqs s3-1..s4-7).
- Numerical model: the opening rationale paragraph, Eq. `eq:s5-1a` and the h-independence paragraph, and the finite-difference flux scheme (eqs s5-3, s5-3a, s5-3b) plus the reservoir update. Also the subsubsection "Modeling permeation for ampoules that experienced complex thermal histories" (2 paragraphs).
- The whole section "Errors related to violation of the steady state concentration profile assumption due to temperature change". It contains eqs s7-1a..s7-3, s4-7a and 5 figures.
- Bounding: Fig `fig:permeative-steady-state-onset-time` and the paragraph quantifying n_t^UB/m (10 h at 400 C, 35 h at 250 C).
- Literature comparison: Fig `fig:permeability-literature-comparison`, the 3He/4He permeation-ratio paragraph, and Fig `fig:relative-permeability-3he-4he`.
- Subsection "Pump-Out and Gas-Preparation Corrections for the Atmosphere-Equilibrated Empty Ampoule".
- The whole "Supplementary Data Tables" section (intro, Fig `fig:predicted-vs-measured-permeation`, 7 data tables).

## Ported: Chapter 2 (into chapter2_SI_merged.tex)
From chapter2goethite_SI_body.tex:
- Subsection "Measurement and Numerical Simulation of Apparent Permeability of Experimental Ampoule".
- Subsection "Consistency of the Bounding Method with Direct Permeation-Step Quantification: The Complete Degas Test" with Fig `fig:ch2-nt-vs-ntss`.
- Section "Analytical Methods": the finite-difference cooling-tube model with its figure, uncertainty for diffusivity inversions, and helium isotope-ratio uncertainty.
- Section "Goethite Permeation Rate Constant Dataset": the raw and fit tables, the 3He permeation-step dataset table, and the concordance subsection with 2 figures.
- The "As a check, at 298.15 K..." Delta G_r check paragraph.
- The paragraph "Driving force and the role of water" (partial vs total pressure).
- Subsection "Forward modeling radiogenic 4He in nature and in the laboratory".
- Subsection "Two-domain alternative".

From chapter2_body.tex:
- The temperature-records paragraph.
- The final-step furnace paragraph (blank, re-extract, sensitivity). The paper body points to it as `sec:ch2-si-finalstep`, so the paragraph was ported whole. Its first two sentences repeat the paper.
- The dataset paragraph and Tables `tab:ch2-distilled-3he` / `tab:ch2-distilled-4he`.
- The paragraph "The kinetic rate parameters fitted to KAF alone predict the independent HDM schedule...".
- The bassal2022 molecular-simulation paragraph.
- SEM Figs `fig:ch2-sem-buffered` (has the gypsum panel) and `fig:ch2-sem-vacuum-interior` (has the BSE cross-section).
- Fig `fig:ch2-isothermal-retention`.

## Not ported because the paper condenses them (consider restoring)
Ch1:
- Fick's-law derivation (eqs s1-1..s1-3).
- Darcy's-law paragraph (studt1962/masaryk1968).
- n_eqm ~ 1e-4 note.
- tau_D << tau_P caveat after eq s1-6.
- Typical G range paragraph tail.
- Body paragraph on K (sec. "in-situ rate constant").
- Cooling-rate parabola details.
- He-in-water diffusivity and solubility numbers (Discussion).
- Omega-assumption paragraph of the bounding derivation.
- Conclusions paragraph recommending the bounding method.
- Atmosphere-equilibrated Quad empty-ampoule details in the analytical paragraphs.

Ch2:
- Detailed ampoule preparation and sealing procedure (544 words, now "following thyer2026method").
- MDD equations `eq:gt_mdd_domain/mix/S` and the isothermal-hold history family.
- HDM plateau release details.
- Contracting-geometry/Avrami projections for the 250 C hold.
- Interstitial-water / LRD hypothesis in the 4He/3He section.
- Recrystallization paragraph (silica dissolution, monteiro2014/2018, heim2006).
- Thermo-section intro, the "Water pressure control" opening paragraph, and the "Goethite dehydration and/or recrystallization" intro paragraphs.
- Pigment conclusion paragraph.
- Fig `fig:ch2-mdd-spectrum-compare`.
- Chapter version of Fig `fig:ch2-ampoule-permeability` (shows the simulated anhydrous points that the ported simulation subsection discusses).
- First conclusions paragraph and the 4He/3He conclusion.

## Open issues to fix by hand (text edits, deliberately not made)
1. `chapter2_SI_merged.tex`, 4He forward-modeling subsection: `Eq.~\eqref{eq:gt_mdd_mix}` is undefined because that equation was condensed out of the paper. This is the only undefined ref in the thesis build.
2. Ported Ch1 text still says "main text Fig./Table" for items that are now in the SI: `fig:diffusive-profile-reequilibration-time`, `fig:long-step-relative-uncertainty`, `tab:ampoule-dimensions`.
3. These citation keys are not in references.bib: thyer2026thesis, thyer2026method, thyer2026data (from goethite_paper_extra.bib), and fechtig1966 (paper SI; probably fechtigkalbitzer1966). Inside the thesis they are self-citations.
4. `GoethitePaper_body.tex` ends with Data Availability, CRediT, competing interests, Acknowledgements and the AI declaration. Chapter 2 of the thesis now prints them, and CRediT duplicates `chapter2_contributions`.
5. Pre-existing paper issues now visible in the thesis: a stray "\textit{Phase diagram.}" line in the paper SI thermo section, and "freen" (green) in the Fig `fig:ch2-ratio-spectra` caption.

Build check: the full dissertation compiled with 0 LaTeX errors. The check used a local pdflatex with siunitx/biblatex stubbed, so citations were not resolved.

## 2026-11-06: internal references replacing citations to thyer2026*

Shared paper files (TubeMethodPaper_body, GoethitePaper_body, GoethitePaper_abstract) use `\ThesisOr{<thesis>}{<paper>}`. It is defined in `dissertation_preamble.tex` to print the thesis variant; each shared file `\providecommand`s the paper variant, so the standalone manuscripts are unchanged (checked: expanding the paper variant reproduces the original files byte-for-byte; GoethitePaper and GoethitePaper_SI render identical text). The thesis-only merged SIs were edited directly. Backups: `*.pre_thyerrefs_20261106`. Not changed: the two `thyer2026ngibbs` Zenodo software citations in Chapter 4 (an external software archive, not thesis content).

| # | File:line | Original | In thesis now | Mode |
|---|---|---|---|---|
| 1 | TubeMethodPaper_body.tex:104 | `greater than 2 \citep{thyer2026thesis}.` | `greater than 2 (Supplement, Sect.~\ref{diffusive-steady-state-concentration-profiles-in-cylindrical-membranes} and Fig.~\ref{fig:numerical-error-volume-ratio-control}).` | switch |
| 2 | TubeMethodPaper_body.tex:172 | `ampoule geometry; \citealp{thyer2026thesis})` | `ampoule geometry; Supplement, Fig.~\ref{fig:permeative-steady-state-onset-time})` | switch |
| 3 | TubeMethodPaper_body.tex:180 | `for a typical ampoule \citep{thyer2026thesis}.` | `for a typical ampoule (Supplement, Fig.~\ref{fig:long-step-relative-uncertainty}).` | switch |
| 4 | GoethitePaper_abstract.tex:5 | `we use the method described in \citep{thyer2026method}` | `we use the method described in Chapter~\ref{ch:apparatus}` | switch |
| 5 | GoethitePaper_body.tex:150 | `within a silica glass tube following \citet{thyer2026method}.` | `within a silica glass tube following Chapter~\ref{ch:apparatus} (\S\ref{sec:ampoules-samples}).` | switch |
| 6 | GoethitePaper_body.tex:165 | `similar ampoules explode above 300$^{\circ}$C \citep{thyer2026method}.` | `similar ampoules explode above 300$^{\circ}$C (Chapter~\ref{ch:apparatus}, \S\ref{sec:ampoules-samples}).` | switch |
| 7 | GoethitePaper_body.tex:169 | `reproduces published diffusivities \citep{thyer2026method}.` | `reproduces published diffusivities (Chapter~\ref{ch:apparatus}, Fig.~\ref{fig:durango-arrhenius-lag-corrected}).` | switch |
| 8 | GoethitePaper_body.tex:198 | `permeation lag with the bounding method of \citet{thyer2026method},` | `permeation lag with the bounding method of Chapter~\ref{ch:apparatus} (\S\ref{bounding-method}),` | switch |
| 9 | GoethitePaper_body.tex:202 | `diffusivities and isotope ratios are described by \citet{thyer2026thesis}.` | `diffusivities and isotope ratios are described in the SI (\S\ref{helium-in-goethite-diffusivity-inversions} and~\ref{helium-isotope-ratio-uncertainty}).` | switch |
| 10 | GoethitePaper_body.tex:737 | `We applied the silica-glass ampoule method of \citet{thyer2026method} to` | `We applied the silica-glass ampoule method of Chapter~\ref{ch:apparatus} to` | switch |
| 11 | GoethitePaper_body.tex:783 | `on Zenodo \citep{thyer2026data}: \url{https://doi.org/10.5281/zenodo.22113166}.` | `on Zenodo: \url{https://doi.org/10.5281/zenodo.22113166}. The step-heat and permeation datasets are also tabulated in the SI (\S\ref{sec:ch2-si-bounding-dataset} and~\ref{sec:ch2-si-detailed-methods}).` | switch |
| 12 | chapter1_SI_merged.tex:567 | `Further details are given by \citet{thyer2026thesis}.` | `Further details are given in \S\ref{modeling-permeation-for-ampoules-that-experienced-complex-thermal-histories}.` | direct |
| 13 | chapter1_SI_merged.tex:627 | `across the ampoule wall \citep{thyer2026thesis}:` | `across the ampoule wall (derived in \S\ref{diffusive-steady-state-concentration-profiles-in-cylindrical-membranes}):` | direct |
| 14 | chapter1_SI_merged.tex:655 | `at each time step \citep{thyer2026thesis}.` | `at each time step (Eqs.~\eqref{eq:s5-3}--\eqref{eq:s5-3b}, below).` | direct |
| 15 | chapter2_SI_merged.tex:19 | `Following the procedures outlined in \citet{thyer2026method},` | `Following the procedures outlined in Chapter~\ref{ch:apparatus} (\S\ref{permeation-step-method}),` | direct |
| 16 | chapter2_SI_merged.tex:27 | `thus Eq. 4 of \citet{thyer2026method} could not` | `thus Eq.~\eqref{eq:n0perm} of Chapter~\ref{ch:apparatus} could not` | direct |
| 17 | chapter2_SI_merged.tex:30 | `bounding method described in \citet{thyer2026method},` | `bounding method described in Chapter~\ref{ch:apparatus} (\S\ref{bounding-method}),` | direct |
| 18 | chapter2_SI_merged.tex:34 | `calculated using Eq. 7 of \citet{thyer2026method}.` | `calculated using Eq.~\eqref{eq:steadystate} of Chapter~\ref{ch:apparatus}.` | direct |
| 19 | chapter2_SI_merged.tex:37 | `of the bounding method is reported in \citet{thyer2026thesis}.` | `of the bounding method is reported in \S\ref{complete-degas-test}.` | direct |
| 20 | chapter2_SI_merged.tex:40 | `following the procedure of \citet{thyer2026method}.` | `following the procedure of Chapter~\ref{ch:apparatus} (\S\ref{in-situ-rate-constant}).` | direct |
| 21 | chapter2_SI_merged.tex:46 | `series were fit to Eq. 6 of \citet{thyer2026method} using` | `series were fit to Eq.~\eqref{eq:incyield} of Chapter~\ref{ch:apparatus} using` | direct |
| 22 | chapter2_SI_merged.tex:58 | `to these data using Eq. 6 of \citet{thyer2026method}.` | `to these data using Eq.~\eqref{eq:incyield} of Chapter~\ref{ch:apparatus}.` | direct |
| 23 | chapter2_SI_merged.tex:74 | `similar to observations discussed in \citet{thyer2026method}.` | `similar to observations discussed in Chapter~\ref{ch:apparatus} (\S\ref{resolving-the-paradoxically-high-apparent-helium-permeability-in-water-filled-tubes}).` | direct |
| 24 | chapter2_SI_merged.tex:85 | `conclusions of this work \citep{thyer2026thesis}.` | `conclusions of this work (\S\ref{si:permlag-concordance}; Fig.~\ref{fig:ch2-permstep-arrhenius-zoom}).` | direct |

## 2026-11-06: archived disused Writing/ files

Moved (not deleted) to `Chapter1/Writing/archive/` and `Chapter2/Writing/archive/`. None of these files is \input by dissertation.tex or by the paper wrappers (TubeMethodPaper, SI, GoethitePaper, GoethitePaper_SI, winsor_mdd_free_report). The `*.tex.pre_*` / `*.tex.bak` backups went to `archive/backups/` (65 files).

- `Chapter1/Writing/chapter1_body.tex`
- `Chapter1/Writing/chapter1_SI_body.tex`
- `Chapter1/Writing/chapter1_bodycoedit.tex`
- `Chapter1/Writing/template.tex`
- `Chapter2/Writing/chapter2_body.tex`
- `Chapter2/Writing/chapter2_body - Copy.tex`
- `Chapter2/Writing/chapter2_abstract.tex`
- `Chapter2/Writing/chapter2goethite.tex`
- `Chapter2/Writing/chapter2goethite_SI.tex`
- `Chapter2/Writing/chapter2goethite_SI_body.tex`
- `Chapter2/Writing/GoethiteThermoExcerpt.tex`
- `Chapter2/Writing/_thermal_history_preview.tex`
- `Chapter2/Writing/ch2_goethite_stability_sections.tex`
- `Chapter2/Writing/chapter2_thermal_history_section.tex`

Makefile: `make chapter2` / `clean` now build GoethitePaper.tex + GoethitePaper_SI.tex instead of the archived chapter2goethite.tex (backup: Makefile.pre_archive_20261106).
