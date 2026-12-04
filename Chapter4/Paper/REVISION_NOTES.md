# nGibbs G-Cubed manuscript: revision notes

These notes go with `Chapter4/Writing/nGibbsPaper.tex` and `nGibbsPaper_SI.tex`, which were built on 2026-11-23 from the thesis text by cuts and moves only. No sentence was reworded. A line-by-line check confirmed this: every prose line in both files exists verbatim in the thesis sources, and the only lines that differ are headings, float wrappers, placeholders and citation markup. The block map is in `PORT_CHANGELOG.md`.

**Length.** The main text is about 13,700 words (about 27 PU) plus 10 figures and 5 tables, so about 42 PU in total. That compares with about 22,000 words and about 30 display items in the chapter. G-Cubed is open access, so no excess-length fee applies, but AGU still asks for concision. Reaching about 30 PU means cutting about 5,000 words. Section B lists where that can come from.

## A. Must fix before submission (missing or non-compliant)

1. **Key Points (1 to 3) and the Plain Language Summary** are both required by G-Cubed and are currently red placeholders. Key Points can have at most 140 characters each and no abbreviations. Possible content (not drafted in the file):
   - deep-learning emulators reproduce the full equilibrium assemblages of MELTS and HeFESTo across broad composition, pressure and temperature
   - mass is conserved exactly and phase abundances stay continuous across phase boundaries
   - the emulators are 10^2 to 10^4 times faster than the parent models, which makes composition a free parameter in inversions and geodynamic models
2. **The abstract is 325 words; the limit is 250.** It also says "This chapter presents". The sentence on uses of the models and the sentence on the PetThermoTools interface are the easiest to trim.
3. **AI-use disclosure.** AGU requires the AI tool and how it was used to be stated in Methods. The chapter defers this to the thesis front matter, which the paper does not have.
4. **Acknowledgments, funding (with grant numbers) and the conflict-of-interest statement** are placeholders. Author contributions go into the CRediT boxes on the submission form; the text is in `chapter4_contributions.tex`.
5. **Open Research.** This section still contains `\todo{on zenodo}` and the sentence "full training datasets are available on request". AGU does not allow "available from the authors". Deposit the training-data subsets and the validation sets with a DOI and cite them. AGU also wants data and software cited in the references, not only given as URLs. That applies to the `\href` links to GEOROC, PetDB, MAGMA and the HeFESTo commits in Methods, which now print as plain text.
6. **"Chapter" wording.** Replace "this chapter" with "this study" in five places: §1.1 (last line of the Motivation paragraph), §5.1 (first sentence), §6 (first sentence), Open Research, and SI Text S14.1.
7. **References AGU may not accept:**
   - `yuan2025igythem` is an AGU Fall Meeting abstract.
   - `gleeson2025` (EarthArXiv) and `loshchilov2017` (arXiv) are preprints. Check whether a published version exists.
   - `hartmeier2026`, `candioti2026` and `yuan2026` must be published, not in press, by acceptance.
8. **Citing the thesis.** Because the SI is not exhaustive, a pointer such as "full derivations and additional validation in Thyer (2027)" would help in the SI introduction (also a placeholder), Data generation (S7) and Training (S9). A thesis can only be cited once it is deposited on CaltechTHESIS with a DOI.
9. **Cross-references between the paper and the SI use the `xr` package.** Before upload, confirm that AGU's build supports this. If it doesn't, hard-code the S-numbers.
10. **Vertical rules (`|`) in the two quality tables.** AGU asks for no vertical lines, and its typesetting may also drop the `\cellcolor` shading that the captions describe.
11. **The SI class has a bug.** `agutexSI2019.cls` throws a non-fatal "Infinite shrinkage found in 'page'" on every page with TeX Live 2022 and later. The bare AGU SI template does this too, so it is not caused by the content. A related quirk: the class floats all SI figures and tables to the end of the document.

## B. Where to cut for length (largest savings first)

1. **The five motivating paragraphs in §1.1** (seismic inversion, lowermost mantle, heterogeneous mantle, magma ocean, mush processes) run to about 1,000 words. Each could be one or two sentences. The lowermost-mantle and magma-ocean material is repeated almost entirely in §4.2 and §6.
2. **The affinity-aware loss (§2.4)** runs to about 1,500 words. It derives the rescaling (Eq. affinity_rescaling) and then sets it aside in favour of the extrapolation (Eq. affinity_extrapolation). The paper only needs the extrapolation, the tanh activation and the loss itself. The rescaling argument and the batch versus fractional-crystallization slope estimates could move to the SI.
3. **The Lagrange derivation (§2.2)** spells out each step for a non-specialist reader. A G-Cubed audience needs the objective, the constraint and the closed-form solution. That would save about 400 words.
4. **Discussion §5.1 (Strengths) largely restates the Results.** §6 (Conclusions) restates the abstract, the Results and §4. Merging Strengths into a short opening for §5 and cutting §6 to one paragraph would save about 900 words.
5. **§2.6 (benchmarking) and §3.6 (performance)** both describe the hardware and the MELTS route. Say it once.
6. **§4.1 (PetThermoTools integration)** repeats the argument for a common interface from Gleeson et al. Two sentences would do.
7. **§4.3 (pHMELTS):** I cut the two review paragraphs on PRIMELT2, PRIMARSMELT and multiple saturation. The remaining paragraph describes a model that does not exist yet and could join the planned work at the end of §5.2. §5.2 cites §4.3, so update that reference if you move it.
8. **Figures:**
   - The two sideways figures in the main text (the liquid lines of descent and the HeFESTo Earth properties) could become portrait figures with fewer panels.
   - The Earth and MELTS phase-section figures could be combined.
   - Figure 1 (the forward-pass schematic) could also illustrate the mass-balance step, which would let you drop text.

## C. Flow and clarity (places where the move exposed a seam)

- **Methods §2.1 now ends at the forward pass,** because the softmax justification moved to Text S3. A one-clause pointer such as "(thermodynamic motivation in Text S3)" would help where the chem heads are introduced.
- **Methods §2.2 jumps from the Lagrange solution straight to "The iterative correction",** because seeding moved to Text S6.3. Its first sentence also points back to `\sssref{sec:mb-lagrange}`, which renders as just a subsection number; check that it reads well.
- **The Compositional basis section** now goes directly from the stoichiometry matrices to "nGibbs accepts one of two inputs…" because the graphite and native-iron paragraph moved to Text S2. It reads acceptably, but the opening sentence of the redox paragraph assumes the reader has just been told that iron is the main redox-active element.
- **The Data generation section** goes from the Mn/Ni paragraph to the state variables, then directly to "Partitioning". The "Data preparation" heading and the filters are in the SI, so a short bridge sentence is needed.
- **A single-sentence pointer stayed in the main text** after its figure moved to the SI: "The activation is shown in Fig. S8" (§2.4). Either fold it into the adjacent sentence or delete it.
- **§3.3 discusses the Mars phase sections in detail, but that figure is in the SI.** Shorten the Mars sentences or keep the Mars figure in the main text.
- **Isentropic and isothermal Mars emulators are mixed.** The phase comparison in §3.3 uses the isentropic emulator, but the property comparison in §3.5 uses the isothermal one. Say why, or use one emulator throughout.
- **"§" is used 35 times.** AGU style is "Section".
- **Discussion §5.1, second paragraph:** "These differences are far smaller…" has no antecedent. The differences it refers to are not stated in that paragraph.

## D. Possible errors noticed while reading (please check)

- **Table 1 (symbol key):**
  - The V row ends "$M \in \{0,1\}$", which should probably be $V$.
  - The f row ends "$b \in \{0,1\}$", which should probably be $f$.
  - The $\hat x$ row's "$\sum x_i = s_i|1-b|$" is unclear.
- **Table of mass-balance symbols:** this defines $\delta b = \Gamma b - \hat m A$, but $\Gamma$ is never defined. The text (Eq. mbr) uses $\delta b = b - \hat m A$ after normalization.
- **Seeding (Text S6.3):**
  - The equation $\hat n_p = a_e b_e$ should probably be $b_e / a_e$, since the abundance needed to supply $b_e$ moles of an element at $a_e$ moles per mole of phase is $b_e/a_e$.
  - The prose says "for every $c$ in $M_{pc}=1$ for phase $\mathcal{U}$", but $\mathcal{U}$ is the set of elements, not a phase.
- **Legality correction (Text S5):**
  - $P$ and $N$ are defined as sums over $\hat x_i > 0$ and $\hat x_i < 0$. All softmax outputs are positive, so these should be sums over components with $q_i > 0$ and $q_i < 0$.
  - The text says the CaO and MgO corrections are applied "to clinopyroxene only". However, the introduction to the section and Fig. S1 say that CaO goes negative mostly in orthopyroxene (6–7% of predicted opx). One of these is wrong.
- **Bulk composition sampling (Text S7.1):** Eq. fO2ratio writes $10^{0.2\log_{10}\Delta\mathrm{FMQ} - 1}$. ΔFMQ is already a log-unit offset, so the extra $\log_{10}$ is probably a notation slip.
- **Affinity-aware loss:**
  - Eq. affloss has a misplaced exponent: `\frac{(\hat y - y)}{c}^2`.
  - `s*[w_p * …]` uses `*` for multiplication.
  - `lim` is set in italic; use `\lim`.
- **§2.4:** "dn/dt" should be "dn/dT".
- **Spelling:**
  - "extention" and "heterogeniety" in §1.1.
  - "at at least" in Text S7.2.
- **Two names for the same data:** the Results introduction and the table captions call these data "held-out test subsets", while Methods calls them "validation". Use one term throughout.

## E. What moved to the SI (for orientation)

- **Text S1–S2:** input normalization, the graphite and native-iron representations, and the component tables.
- **Text S3:** the softmax justification.
- **Text S4–S5:** the pyroxene and spinel reparameterization and the legality correction.
- **Text S6:** why the Lagrange form is used, regularization, and seeding.
- **Text S7–S8:**
  - fO₂ assignment
  - execution: code versions, machines, suppressed phases, resampling, attrition
  - coverage figures
  - data-preparation filters
- **Text S9:**
  - figures on softplus, affinity activation and the loss map
  - the table of loss hyperparameters
  - the training schedule
- **Text S10–S12:** evaluation of the temperature model, the property pseudocode, and the benchmark protocol (including the MELTS property-route benchmark).
- **Text S13:** Mars phase and property figures, the EOS-term decomposition figure, and the MELTS property figure.
- **Text S14:** installation, the code listings with their output, and the HeFESTo-versus-nGibbs comparison of phase profiles.
