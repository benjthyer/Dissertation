# Dissertation revision plan: abstracts, Chapter 3 carry-over, and figure order (2026-12-05)

Nothing in the dissertation has been changed. Line numbers refer to the `.tex` files as saved on 2026-12-05 around 12:15 PT. Page numbers are the printed page labels in `dissertation.pdf` as compiled on 2026-12-05 at 11:38 PT. `HeInSulfides_Main_Body.tex` was edited after that compile, so Chapter 3 page numbers are approximate (line numbers are current). Proposed text is LaTeX, ready to paste. **[Ben]** marks a decision or fact only you can supply.

Contents
0. Dissertation abstract and introduction: passages to update for the Chapter 3 changes
1. Chapter abstracts: shorter versions
2. Figure citation order, placement and distribution
3. Other problems noticed along the way

---

## 0. Dissertation abstract and introduction: Chapter 3 carry-over

Three passages need changing. Everything else in the front matter and introduction that mentions sulfides (introduction lines 74–75, 107–108 and 142–143) is general motivation and still fits.

**0a. `Introduction/abstract.tex`, lines 31–35.** The current text says ages "depend on uranium- and thorium-bearing inclusions and must be interpreted locality by locality," which is the framing Chapter 3 dropped. It also says pyrite is "comparable to or exceeding monazite"; the chapter now says "comparable to monazite."
```latex
Chapter~\ref{ch:sulfide} shows that pristine pyrite is among the most helium-retentive minerals
studied, comparable to monazite. U-Th/He ages of sulfides from the Gympie gold field fall within
the range of independent age constraints but scatter widely, and ages from the Kidd Creek massive
sulfide deposit show that sulfides can lose much of their helium in nature.
```
This also brings the dissertation abstract from 318 words to about 305. The file's header comment says the target is 300 or fewer. Trimming "for the sample studied" (line 29) and "a software package of" (line 36) gets it there.

**0b. `introduction/introduction.tex`, lines 113–118.** Three problems with the current text: "Pyrite and arsenopyrite prove highly retentive" (arsenopyrite now carries the pyrite-rim caveat); "date Mesozoic mineralization at the Gympie gold field… and Archean mineralization at Kidd Creek" (the chapter no longer claims to date mineralization at either site, and the Gympie mean of 258 Ma is not clearly Mesozoic); and the closing inclusion sentence. Replace lines 113–118 with:
```latex
Chapter~\ref{ch:sulfide} applies the method to sulfides, the primary hosts of many critical metals.
Pristine pyrite proves highly retentive, comparable to monazite \citep{farley2007}, whereas fractured
pyrite is less retentive and arsenopyrite results are complicated by reaction with the buffer. I then
test U-Th/He dating of sulfides from the Gympie gold field in Queensland, Australia, and the Kidd
Creek volcanogenic massive sulfide deposit in Ontario, Canada. Gympie ages fall within the range of
independent age constraints but scatter widely, and Kidd Creek ages require substantial helium loss
in nature, possibly by low-temperature recrystallization.
```

**0c. Chapter title.** `Chapter3/chapter3.tex` titles the chapter "(U-Th-Sm)/He Sulfide Geochronology," and that title appears in the table of contents and on the SI title page. The new abstract leads with the step heats and treats dating as a test of the method. Your working title in the project notes ("Sulfur-Buffered Helium Step Heat Experiments of Sulfides…: Implications for Sulfide Geochronology") now fits better. **[Ben: your call.]**

---

## 1. Chapter abstracts: shorter versions

| Chapter | Now (words) | Proposed (words) | Where the length comes from |
|---|---|---|---|
| 1 (method) | 333 | 208 | Long motivation; two sentences describing the ampoule; "novel", "opening new avenues" |
| 2 (goethite) | 355 | 213 | The thermodynamic explanation in full; the closing "future experiments" sentence |
| 3 (sulfides) | 448 | 219 | Long opening; arsenopyrite caveat in two sentences; Gympie interpretation |
| 4 (nGibbs) | 325 | 201 | Motivation paragraph lists three problem types and then restates the need |
| 5 (Draaikraal) | 508 | 216 | Two sentences of general Bushveld background; description of the synform and lineament in full field detail |
| Dissertation | 318 | ~300 | See 0a |

Common patterns worth avoiding in all of them: background that a reader of the dissertation already has from the introduction; describing the method in more detail than the result needs; and closing sentences about future possibilities. The proposals below keep every number, macro and citation that the current abstracts use, except where noted.

What each proposal drops, so you can put back anything you want:
- **Ch. 1:** "This paper introduces a novel method", the vapor-saturation clause, and the closing "opening new avenues…" sentence.
- **Ch. 2:** "the first helium step heat experiment" (a priority claim worth keeping only if you are sure of it), the driving-force comparison (now one clause), and the closing sentence about future experiments.
- **Ch. 3:** the sentence on helium isotopes tracing fluids, the method-failure detail beyond the three minerals, "apatite" in the retentivity list (Chapter 3 plan §6.2: the body doesn't support it), and "contain rutile and feldspar inclusions." Uses the wording proposed in the Chapter 3 plan §6.4–6.5 ("A fractured pyrite…"; "scatter well beyond analytical uncertainty").
- **Ch. 4:** "lookup tables cannot cover", "differentiable, run on CPUs or GPUs", and the closing "make composition a practical free parameter…" sentence. (That last point is also made in the dissertation abstract.)
- **Ch. 5:** the province list, "Field research at key localities… invaluable insights", "agricultural town", and "The country rocks appear to be displaced over 1 km into the plutonic RLS". **[Ben: that last one is a result; put it back if it matters to you.]**

### Chapter 1 (`Chapter1/Writing/chapter1_abstract.tex`)
```latex
Helium isotope studies and U-Th/He geochronology of sulfides and hydrous minerals could date
hydrothermal mineralization directly, but only if the conditions under which these minerals retain
helium are known. Conventional helium step heat experiments cannot measure this, because these
minerals decompose under high temperature and high vacuum. This chapter presents a method for step
heat experiments under water- or sulfur-saturated conditions. The mineral is sealed in a silica glass
ampoule that holds a saturated vapor inside the ultra-high vacuum of the extraction line, and the high
helium permeability of fused silica allows evolved helium to be measured with standard procedures.
We present the framework for separating helium permeation through the ampoule (\emph{permeation lag})
from helium release by the mineral. Permeation lag follows a first-order model and is corrected by
either the \emph{permeation step method}, which measures the ampoule's residual helium with
low-temperature steps, or the \emph{bounding method}, which bounds it from above during long steps at
steady state. Both require the ampoule's permeation rate constant, which can be measured during the
experiment. Experiments with empty ampoules and ampoules containing water, sulfur, or Durango apatite
show that permeation lag is readily correctable. In water-saturated ampoules, however, the permeation
rate decreases over time and must be monitored throughout the experiment.
```

### Chapter 2 (`Chapter2/Writing/GoethitePaper_abstract.tex`; keep the `\providecommand{\ThesisOr}` line above the text)
```latex
(U--Th)/He dating of goethite (FeOOH) can date weathering and laterite formation directly, but
interpreting goethite He dates requires knowing when goethite retains radiogenic helium. Vacuum step
heats convert goethite to hematite and record dehydroxylation rather than diffusion
\citep{farley2024}. \ThesisOr{Using the method of Chapter~\ref{ch:apparatus}}{Using the method of
\citet{thyer2026method}}, we heated proton-irradiated goethite Win-06-01b (Flinders Ranges, South
Australia) in a water-saturated silica glass ampoule through prograde and retrograde cycles between
170 and 250\,\textdegree C over about 40 days. Apparent $^3$He diffusivities are about seven natural
log units lower than in vacuum and, beyond 7\% cumulative release, define an Arrhenius array with an
activation energy of \ChTwoEa{}~$\pm$~\ChTwoEaErr{}~kJ/mol and a closure temperature of
\ChTwoTc{}~$\pm$~\ChTwoTcErr{}\,\textdegree C at 10\,\textdegree C/Ma. Reanalysis of published vacuum
step heats of the same sample shows first-order conversion to hematite, whereas the water-saturated
release follows multiple diffusion domain systematics. Thermodynamic and nucleation modeling shows
that water saturation suppresses hematite nucleation on experimental timescales; if fluid-mediated
conversion or recrystallization occurred, the diffusivities are upper bounds. A four-domain model
places 97\% of the $^3$He in a domain that is nearly quantitatively retentive at 25\,\textdegree C over
billion-year timescales. The $^4$He/$^3$He spectrum still requires natural helium loss, consistent
with either steady cooling from 76--80\,\textdegree C at 150--175~Ma or burial to a Late Cretaceous
peak of 58--65\,\textdegree C.
```

### Chapter 3 (`Chapter3/Writing/HeInSulfides_abstract.tex`)
```latex
Interpreting helium isotope data and U-Th/He ages of sulfides requires knowing when sulfides retain
helium and how they lose it, and both are poorly understood. Sulfides decompose in conventional
vacuum step heats, so we sealed proton-irradiated single crystals in silica glass ampoules under high
sulfur ($\pm$ arsenic) fugacity and step heated them to 600\textdegree C. The method did not
stabilize chalcopyrite, chalcocite or marcasite. Galena follows multiple diffusion domain behavior
(activation energy near \ChThreeCCpEa\ kJ/mol) but is too weakly retentive to be useful. Pristine
pyrite is about as helium-retentive as monazite and more retentive than zircon, hematite and goethite.
A fractured pyrite is less retentive and, on retrograde steps, shows a higher apparent activation
energy (\ChThreeRustEa\ $\pm$ \ChThreeRustEaErr\ vs.\ \ChThreeLVCOEa\ $\pm$ \ChThreeLVCOEaErr\
kJ/mol). Arsenopyrite appears about as retentive as zircon, but a pyrite rim formed during the
experiment may bias this result high. We then tested U-Th/He dating at two localities. Arsenopyrite
from Au ores of the Gympie formation, Queensland, Australia, yields a mean age of 258 $\pm$ 35~Ma,
within the range of Ar/Ar and K/Ar ages of the host rocks and mineralized veins
\citep{holcombe1997,little1995}, but with scatter well beyond analytical uncertainty.
Pyrite/arsenopyrite from the 2.7~Ga Kidd Creek VMS deposit, Ontario, Canada, yields ages of
465--1600~Ma, which require substantial helium loss, possibly by low-temperature recrystallization
rather than volume diffusion.
```

### Chapter 4 (`Chapter4/Writing/chapter4_abstract.tex`)
```latex
Thermodynamic models that compute equilibrium phase assemblages by free energy minimization, such as
\textsc{MELTS} and \textsc{HeFESTo}, are often the computational bottleneck in seismic inversions for
mantle composition, geodynamic models of a heterogeneous mantle, and models of magmatic systems.
Machine-learning surrogates built to date each emulate a narrow slice of their parent model. This
chapter presents \emph{nGibbs}, general deep-learning emulators of \textsc{MELTS} 1.0.2 and 1.2.0 and
of the \textsc{HeFESTo} models of the Earth and Mars mantles across broad ranges of pressure,
temperature and bulk composition. Each emulator predicts the full equilibrium assemblage, the
abundance of every phase and the composition of every solution phase. Phase abundances vary
continuously across phase boundaries, mass is conserved, and physical properties are computed with
the parent models' own equations of state. On validation compositions distinct from the training
data, the emulators predict the presence of the major phases with precision and recall of 0.93 or
better and conserve every element to a median relative error of about $5\times10^{-6}\%$. Along a
depleted-mantle isentrope, densities and seismic velocities differ from \textsc{HeFESTo} by 0.02\% on
average. The emulators run two (\textsc{MELTS}) to four (\textsc{HeFESTo}) orders of magnitude faster
than their parent models and can replace \textsc{alphaMELTS} in \textsc{PetThermoTools} workflows.
```

### Chapter 5 (`Chapter5/Writing/chapter5_abstract.tex`)
```latex
The Rustenburg Layered Series of the Bushveld Complex is among the world's best examples of a layered
mafic-ultramafic intrusion, yet the tempo and nature of its formation remain debated, and many
well-exposed areas are poorly studied. Draaikraal, in the eastern limb (Mpumalanga), lies where the
platinum-rich Critical and Main Zones meet the intrusion's margin, in a recessive valley capped by
ironstone laterites. The area hosts the Kliprivier Synform, modestly rotated, locally pegmatitic
plutonic rocks without modal layering, together with Marginal Zone sills intercalated with
migmatized quartzite and calc-silicate hornfels; and the Draaikraal Lineament (named here), a
recessive linear feature extending from the country rocks into the middle Main Zone. Structural
measurements and correlation of mottled anorthosite marker beds show that these beds are not
displaced across the lineament, as previous studies suggested. The Kliprivier Synform deformed
synmagmatically; I interpret it as a monocline formed by laccolithic uplift of the country-rock roof
during intrusion of middle Critical Zone sills beneath the UG2 chromitite, Merensky Reef and Main
Zone, which appear undisturbed. The lineament parallels the surface projection of the synform's axial
plane. The recessive Main Zone south of the lineament is attributed to greater contamination by
fluids from devolatilizing floor sediments, whereas the resistant Main Zone to the north was shielded
by thick underlying Critical Zone rocks.
```


---

## 2. Figure citation order, placement and distribution

### How this was checked

I traced every `\input` from `dissertation.tex`, found each numbered figure (a `figure` environment with a `\caption`) and every `\ref`, `\cref` and `\ref{a}--\ref{b}` range that points to it, and mapped source lines to printed pages with `dissertation.synctex.gz`. Rules applied:
- **"Cited in the text"** means cited outside any figure or table. A citation inside another figure's caption does not count.
- **Order** means the first text citations of a chapter's figures occur in numerical order. A range such as "Figs. 4.6–4.8" counts as citing 4.7.
- **Placement** compares the page a figure lands on with the page of its first text citation.

The script lives outside your folders; I can rerun it after you edit.

**Summary.** 110 figures (Chapter 1: 32, of which 23 are in its SI; Chapter 2: 23, 14 in SI; Chapter 3: 19, 3 in SI; Chapter 4: 27; Chapter 5: 8). Appendices A and B have no numbered figures.
- **Main text:** 14 first citations out of order, across all five chapters. All 14 are fixed by the changes in 2.2, which I checked by rerunning the analysis with those changes applied: zero breaks remain in any chapter's main text.
- **SI:** 12 figures are never cited in text (2.4), and most SI order breaks are knock-on effects of those.
- **Main text citing SI figures:** these break the order because SI figures continue the chapter's numbering. The structural fix in 2.1 removes that whole class at once.

### 2.1 Structural fix: number SI figures separately

SI figures currently continue the chapter's numbering (Chapter 1's SI starts at Figure 1.10). Every main-text citation of an SI figure is therefore a "future" citation, and these account for most of the order breaks in Chapters 1–3 (e.g., Fig. 1.11 cited on p. 10 before Figs. 1.3–1.10 have appeared; Figs. 1.25, 1.26, 1.28 and 1.29 cited from the main text 40+ pages before they appear). Numbering the SI separately is the standard solution and fixes all of them at once. Add to the `ChapterSI` environment in `dissertation_preamble.tex` (after the `\renewcommand{\thesubsection}` line, around line 322), matching your existing "1.2s" style for SI sections:
```latex
  \setcounter{figure}{0}\setcounter{table}{0}
  \renewcommand{\thefigure}{\thechapter.\arabic{figure}s}
  \renewcommand{\thetable}{\thechapter.\arabic{table}s}
  % hyperref anchors, for the same reason as \theHsection above
  \renewcommand{\theHfigure}{\thechapter.\arabic{figure}s}
  \renewcommand{\theHtable}{\thechapter.\arabic{table}s}
```
The `\renewcommand`s are local to the environment, so the next chapter's numbering is unaffected. Figures would then read "Figure 1.2s." If you prefer "Figure S1.2", use `S\thechapter.\arabic{figure}`. Tables are included so they behave the same way; drop those two lines if you'd rather leave tables alone. **[Ben: your call on style.]**

With this change, main-text citations of SI figures already come in SI order in Chapters 1 and 3. In Chapter 2 there is one inversion: `GoethitePaper_body.tex` line 527 cites `fig:ch2-si-mdd-3he-fits` (would be 2.10s) before line 558 cites `fig:gt_PT` (2.9s). It is harmless; swap the two SI figures only if you want it perfect.

### 2.2 Main-text order breaks and fixes

Each break below gives the citation, what it skips, and a fix. Fixes are of three kinds: replace an early "preview" citation with a pointer to the section where the figure is discussed; move the figure up to its first citation; or both. In every case where a figure moves, its new position also reduces a figure-free stretch (2.6).

**Chapter 1 (`Chapter1/Writing/TubeMethodPaper_body.tex`)**

| Citation | Skips | Fix |
|---|---|---|
| Line 138 (Methods › Measuring the Ampoule's Rate Constant In Situ) cites `fig:insitu-examples` (1.7) | 1.4–1.6 | Replace "(Fig.~\ref{fig:insitu-examples})" with "(\S\ref{sec:results-insitu})". |
| Line 149 (same subsection) cites `fig:insitu-lambda` (1.6) | 1.4, 1.5 | Replace "(Fig.~\ref{fig:insitu-lambda})" with "(\S\ref{sec:results-insitu})". |
| Line 250 (Results › Water and Sulfur Ampoules) cites `fig:water-tube-declining-yield` (1.9) | 1.8 | Move the figure (lines 288–293, now in Discussion) to just after line 250. It becomes 1.8 and `fig:durango-lambda-selfcal` becomes 1.9. |

Both in-situ figures are first cited again at line 243, in Results › In Situ Rate Constants, in the right order. Moving the water-tube figure also brings it from 4 pages after its first citation to the same page.

**Chapter 2 (`Chapter2/Writing/GoethitePaper_body.tex`)**

| Citation | Skips | Fix |
|---|---|---|
| Line 248 (Methods › Kinetic and Diffusive Reductions) cites `fig:gt_arrhenius` (2.4) | 2.2, 2.3 | Replace with "(\S\ref{sec:gt_kin_results})". |
| Line 289 (Methods › Multiple Diffusion Domain and Thermal History Modeling) cites `fig:ch2-mdd-heatmaps` (2.9) | 2.2, 2.3, 2.5–2.8 | Replace with "(\S\ref{sec:gt_thermal_history})". |

Both figures are cited again in their Results/Discussion sections in order. This also removes the largest placement gap in the chapter (2.9 currently appears 14 pages after its first citation).

**Chapter 3 (`Chapter3/Writing/HeInSulfides_Main_Body.tex`)**

| Citation | Skips | Fix |
|---|---|---|
| Line 342 (Methods › U-Th/He Geochronology › Sample Preparation) cites `fig:ch3-kidd-creek-arsenopyrite-twin` (3.13, the multi-panel figure at lines 1176–1196) | 3.4–3.12 | **Option A (recommended):** move the whole figure to Sample Preparation, after line 348. It shows the dated material, so Methods is a natural home. It becomes 3.4, and Discussion › Origin of Radiogenic Helium (lines 1162–1166) refers back to it. This also puts a figure into the 11-page figure-free stretch of Methods (2.6). **Option B:** drop the citation at line 342 and leave the figure where it is. |
| Line 818 (Results › Pyrite/Arsenopyrite U-Th/He Ages from Kidd Creek) cites `fig:ch3-kiddcreek-age-vs-eu` (3.16, at lines 1231–1238 in Discussion) | 3.10–3.12, 3.14, 3.15 | Move the figure to the end of the Kidd Creek results subsection (after line 822, before `\subsection{Arsenopyrite U-Th/He Ages from Gympie}`). The two age-vs-eU figures (Kidd Creek, Gympie) then sit side by side in Results, which reads well. It currently appears ~12 pages after its first citation. |

**Chapter 4 (`Chapter4/Writing/Chapter4_main_body_text.tex`)**

All the Chapter 4 breaks come from Methods previewing Results figures.

| Citation | Skips | Fix |
|---|---|---|
| Line 1600 (Methods › Material Properties from Phase Equilibria) cites `fig:ch4-eos-terms` (4.21) | 4.15–4.20 | Replace with "(\S\ref{ch4-results-properties})". |
| Lines 1627–1628 (same subsection) cite Figs. `fig:ch4-sections-property-hefesto-earth`–`fig:ch4-sections-property-melts102` (4.19–4.22) | 4.15–4.18 | Replace "Figs.~\ref{…}--\ref{…} compare" with "Section~\ref{ch4-results-properties} compares" (or "We compare… in \S\ref{ch4-results-properties}"). |
| Line 1656 (Methods › Performance benchmarking) cites `fig:ch4-melts-props-performance` (4.24) | 4.15–4.18, 4.23 | Replace with "(\S\ref{ch4-results-performance})". |

All four figures are cited again in Results › Material properties and temperature / Computational performance, in order. These fixes also remove the largest placement gaps in the chapter (12–19 pages).

**Chapter 5 (`Chapter5/Writing/chapter5_body.tex`)**

| Citation | Skips | Fix |
|---|---|---|
| Line 237 (Methods › Field Methods) cites `fig:ch5-lithological-map` (5.3) | 5.2 | Replace "(Figure~\ref{fig:ch5-lithological-map})" with "(\S\ref{sec:ch5-lithologic-descriptions})", or drop it. The map is cited again at the start of Results. |
| Line 267 (Methods › Structural Measurements) cites `fig:ch5-stereonets` a and b (5.7) | 5.2, 5.4–5.6 | Replace with "(\S\ref{sec:ch5-structural-observations})". The figure is cited again there. |
| Line 427 (Results › Lithologic Descriptions › Rz) cites `fig:ch5-photo60-deformation` (5.8, in Discussion at lines 1100–1124) | 5.4–5.6 | **Option A (recommended):** move the figure up to the Rz description, after the paragraph containing line 427. It becomes 5.4 and fills the 13-page figure-free stretch of Lithologic Descriptions (2.6); the Discussion refers back to it. **Option B:** replace the line-427 citation with a pointer to Discussion › Origin of the Kliprivier Synform. |

### 2.3 Check of the fixes

I reran the analysis with the replacements and moves above (Option A in Chapters 3 and 5). Result: **no out-of-order first citations remain in the main text of any chapter.** With Option B instead of A in Chapters 3 and 5, the result is the same.

### 2.4 SI: uncited figures and order within each SI

With separate SI numbering (2.1), each SI should cite its own figures in order. The SI problems are mostly figures that its text never cites. Each one leaves a hole that pushes every later citation out of order.

**Never cited in text (caption-only or not at all):**

| Figure | Label | Location | Suggested fix |
|---|---|---|---|
| 1.10 | `fig:durango-stepheat-lag-simulation` | `chapter1_SI_merged.tex` line 51 | SI section "Simulated and Measured Effects of Permeation Lag" (lines 48–99) contains only figures and a table, with no text at all. Add a two- or three-sentence paragraph after line 48 that cites 1.10, 1.11 (`fig:durango-stepwise-yields`) and 1.12 in order. |
| 1.12 | `fig:simulated-arrhenius-lag-artifact` | line 92 | As above. |
| 1.27 | `fig:permeability-literature-comparison` | line 1195 | Cite it in the first sentence of its section (line 1188), before the histograms. |
| 1.31 | `fig:s-insitu-fits` | line 1276 | Cited only in another caption. Add a citation in the text of SI section "In-situ Measurements of the Rate Constant" (line 1270). |
| 1.32 | `fig:predicted-vs-measured-permeation` | line 1310 | Add a citation in "Supplementary Data Tables" (line 1291), or move it next to the permeation histograms it relates to. |
| 2.15 | `fig:ch2-goethite-cooling-rate` | `chapter2_SI_merged.tex` line 205 | Cite it in "Finite Difference Diffusion Model of Cooling Tube" (line 178). |
| 2.21 | `fig:ch2-sem-buffered` | line 1126 | Caption-only. Cite in "Supplementary Background and Figures" (line 1102). |
| 2.22 | `fig:ch2-sem-vacuum-interior` | line 1140 | As above. |
| 2.23 | `fig:ch2-isothermal-retention` | line 1156 | As above. |
| 3.17 | `fig:ch3-si-stepheat-grid-pyrite` | `HeInSulfides_SI_body.tex` line 112 | Caption-only (from the other grid's caption). Cite it in the main-text Results › Sulfide Step Heat Experiments, where the per-experiment tables are introduced (line 688), and swap the two grid figures so the Cu/Pb/As grid, which the SI text cites first (line 70), comes first. |

**Cited only from the main text, never in their own SI:** 1.11, 1.25 (`fig:permeative-steady-state-onset-time`; cite it in "Derivation of the Bounding Method", around line 1136), 2.13 (`fig:ch2-ampoule-post`; cite near line 94) and 3.19 (`fig:ch3-gympie-4he-outlier-si`; cite in the SI geochronology section, line 196). This is acceptable, but a one-clause citation in the SI text makes the SI read on its own.

**Order within an SI, after the fixes above:**
- **Ch. 2 SI, lines 73–74:** `fig:ch2-ampoule-dims` (2.12) is cited before `fig:ch2-ampoule-permeability` (2.11). Swap the two figure environments (lines 63–71 and 87–92), or swap the order of the two citations.
- **Ch. 2 SI, line 168:** `fig:ch2-diffusivity-comparison` (2.16) and `fig:ch2-permstep-arrhenius-zoom` (2.17) are cited in the bounding-method consistency section (line 157) but placed in a later section (lines 553–564). Move both figures to just after line 168, and drop the figure citation at line 85, whose `\S\ref{si:permlag-concordance}` already points to the discussion.

I reran the check with these SI changes: the only SI breaks left were the two noted for 1.27 and 3.17, which the fixes in that table address.

**Two wrong labels in the Chapter 1 SI.** Lines 951 and 1165 say "main text Fig.~\ref{…}" for `fig:diffusive-profile-reequilibration-time` and `fig:long-step-relative-uncertainty`, but both figures are in the SI. Delete "main text".

### 2.5 Figures far from their first citation

After the 2.2 fixes, these main-text figures still land two or more pages after their first citation (printed pages from the 11:38 compile):

| Figure | First cited | Lands | Likely cause and fix |
|---|---|---|---|
| 1.3 `durango-arrhenius-lag-corrected` | p. 10 | p. 12 | Float queue behind 1.2. Use `[htbp]` instead of `[t]`, or accept. |
| 1.5 `schematic-bounding` | p. 16 | p. 18 | Two `[t]` floats back to back (1.4, 1.5). Same remedy. |
| 2.3 `ch2-delta-zoom` | p. 92 | p. 94 | Follows 2.2 with only a few lines between; accept, or combine 2.2 and 2.3 as panels. |
| 3.3, 3.4, 3.7–3.9, 3.11, 3.14, 3.15 | various | +2 pp each | Chapter 3 was edited after the compile; recheck after recompiling. 3.6–3.9 are four figures in three pages (see 2.6). |
| 4.8 `coverage-harker-melts120` | p. 259 | p. 262 | Four coverage figures (4.5–4.8) are cited in one sentence and queue up. Consider combining 4.6–4.8 (three Harker coverage plots) into one multi-panel figure. |
| 4.16, 4.17 | p. 286 | pp. 288–289 | Same pattern: several figures cited together. |
| 4.26, 4.27 `earth-mantle`, `-phases` | p. 306 | pp. 311, 313 | By design: the figures are `[H]` under the listing and its printed output. Move the citation sentence (line 2036) to after the listing ("The resulting profiles are shown in Figs. …"), so the citation and figures are adjacent. |
| 5.6 `kliprivier-map` | p. 342 | p. 344 | Three figures (5.4–5.6) are cited within a page; see 2.6. |

### 2.6 Distribution of figures through the text

Main-text pages and figure positions (printed pages; Chapter 3 approximate):

| Chapter | Main-text pages | Figures | Pages per figure | Longest stretches with no figure | Clusters |
|---|---|---|---|---|---|
| 1 | 5–27 | 9 | 2.6 | 4 pp (pp. 13–16, 18–22) | none |
| 2 | 83–108 | 9 | 2.9 | 6 pp (Methods, pp. 87–93) | 2.6 and 2.7 on p. 100 |
| 3 | 152–204 | 16 | 3.3 | ~11 pp (Methods, pp. 170–181); ~8 pp (Introduction, pp. 152–160) | 3.6–3.9 on pp. 181–183; 3.13–3.16 on pp. 198–200 |
| 4 | 223–317 | 27 | 3.5 | 17 pp (Introduction and early Methods, pp. 223–240); 9 pp (pp. 240–249) | 4.5–4.8 on pp. 259–262; 4.15–4.24, ten figures on pp. 287–301 |
| 5 | 318–361 | 8 | 5.5 | 13 pp (Lithologic Descriptions, pp. 329–342); 12 pp (Discussion, pp. 349–361) | 5.4–5.6 on pp. 342–344 |

How the 2.2 fixes change this:
- **Chapter 3:** Option A moves the sample-image figure into Methods (around p. 166) and the Kidd Creek age-vs-eU figure into Results (around p. 188). Both clusters at pp. 181–183 and 198–200 thin out, and the Methods gap shrinks.
- **Chapter 5:** Option A puts the photo-60 deformation figure in Lithologic Descriptions (around p. 331), splitting the 13-page gap.
- **Chapter 1:** the water-tube figure moves from p. 27 to about p. 23, evening out the last third of the chapter.

Further options, all **[Ben]**:
- **Chapter 5 is the least evenly illustrated chapter.** Lithologic Descriptions (pp. 329–342) and most of the Discussion (pp. 349–361: tennis balls, mottled anorthosites, Marginal Zone) have no figures. Appendix A's annotated field photographs are an obvious source: one representative photo each of the Critical Zone, the mottled anorthosite marker beds and the spheroidal pyroxenite aggregates ("tennis balls") would give those sections something to point to.
- **Chapter 4 opens with 17 pages of text** before Fig. 4.1. A single workflow schematic in the Introduction (parent model → training data → emulator → equations of state → applications) would anchor the chapter. That would be a new figure.
- **Chapter 4, pp. 287–301:** ten figures in 15 pages. Combining 4.15–4.17 (phase sections) or 4.19, 4.20, 4.22 (property sections) into fewer multi-panel figures would thin this out and also shorten the chapter.
- **Chapter 3, pp. 181–183:** 3.6–3.9 are four step-heat figures in a row. The two Rustenburg panels (3.8 Arrhenius, 3.9 delta) could become one two-panel figure, as Chapter 2 already does for its MDD figure.

---

## 3. Other problems noticed along the way

- **No conclusion chapter.** `dissertation.tex` has an Introduction but no Conclusion, though your project notes plan a short one that points to the Bushveld field work and literature review in the appendices. The last paragraph of the Introduction (lines 142–146, "The Bushveld is a fitting place to end…") currently does that job.
- **List of Figures is commented out** (`dissertation.tex`, "Temporarily commented out to save space"). It is required for the final version under most Caltech formatting rules; worth turning back on before the format check.
- **Dissertation title.** `dissertation.tex` uses "Recipes for Rare Metal Ores: Magmas, Metasomatism, and Meteoric Mobilization…", while the project notes give "From Surface to Core…". Presumably the former is current; mentioned only in case it isn't.
- **Typo, Chapter 2 SI line 73:** "ampouole" → "ampoule".
- **Recompile before the next check.** The Chapter 3 body changed after the last compile, so its figure numbers in `dissertation.aux` are stale (the old Figs. 3.14–3.20 are now 3.14–3.19). Cross-references will be right after the next two LaTeX passes.
