# Chapter 3 revision plan: propagating the new abstract (2026-12-02)

Nothing in the chapter has been changed by Claude. **Updated 2026-12-03:** line numbers in §§2–7 now refer to `Chapter3/Writing/HeInSulfides_Main_Body.tex` as saved on 2026-12-03 (after Ben applied most of §1) unless another file is named. §1's line numbers are from 2026-12-02 and are kept for the record. §1b is new. Proposed text is LaTeX, ready to paste. Bracketed notes like **[check]** mark points you should confirm before pasting.

Contents
1. Pyrite: drop the fast-pathway mechanism and argue for smaller domains (mostly applied)
1b. Leadville pyrite: remove the surface-area argument (new, 2026-12-03)
2. Arsenopyrite: the pyrite-armor caveat (Barton 1969)
3. Kidd Creek: less focus on inclusions, remove the inclusion-size model, argue for non-diffusive helium loss
4. Gympie: less geologic interpretation, scatter treated as methodological (includes the correlation analysis)
5. Remove the claim that inclusion-free sulfides are low in eU
6. Other changes from the new abstract that need to be carried through the chapter
7. Changes outside Chapter 3 (dissertation abstract, introduction, code comments)

---

## 1. Pyrite: drop the fast-pathway mechanism and argue for smaller domains

**Status 2026-12-03: Ben has applied 1a–1e in the text.** Still open:
- **Line 775:** a stray Markdown code fence (```` ``` ````) was pasted after the Rustenburg results paragraph. LaTeX will typeset it as backticks. Delete it.
- **Line 1461:** typo "fromone" → "from one".
- **Line 1054** ends "…however the high activation energy suggests a distinct helium release mechanism." That sits a little uneasily with line 1087 ("We cannot confidently offer a mechanistic interpretation…"). A softer version: "…although the steep retrograde arrays require an additional, unidentified process."
- **1f and 1g are not done yet:** `write_chapter3_macros.py` (line 117) still writes "short-circuit/pipe-diffusion fast pathway" into the derived-values header, and `fig_ch3_step_heat_regressions.py` (line 139) still titles the Rustenburg plot "Apparent 3He Diffusivity."
- The surface-area clause at the end of the Conclusions paragraph (lines 1462–1465) is handled in §1b.


### How to interpret the distinct activation energy conservatively

What the data show: the Rustenburg pyrite's *retrograde* steps form tight, parallel, steep arrays (Ea = 300.6 ± 7.3 kJ/mol, n = 5, R² = 0.998). The upper envelope of its diffusivities (the highest D/a² at each temperature) follows a shallower slope, similar to the Leadville prograde array (199.1 ± 3.5 kJ/mol) but offset to higher D/a² (lines 1048–1056; Fig. `ch3-rustenburg-arrhenius`).

- **The offset to higher D/a² fits smaller effective domains.** The same bulk process acting over smaller domains moves the Arrhenius array up without changing its slope. The pervasive micron-scale fractures (Fig. `ch3-rustenburg-control-fractures`) would subdivide each grain into such domains. The Leadville grain-size result (smaller aliquots carry more of the least-retentive material, §`ch3-leadville-pyrite-sulfur-liquid-control`) points the same way.
- **The steep retrograde slope does *not* follow from smaller domains alone.** Domains that share one activation energy produce retrograde arrays parallel to it, whatever their size. I would report it and leave it unexplained, listing the candidates without choosing among them:
  1. **The retrograde slope may be the more faithful one.** In MDD systems, prograde steps that progressively exhaust the least-retentive domains can produce apparent slopes shallower than the domains' true activation energy. Retrograde steps are less affected (cf. `lovera1991` **[check that this is the right citation for this point]**). If so, the steep value is a real property of the Rustenburg domains. That would also raise the question of why the Leadville retrogrades don't show it.
  2. **The sample may have changed during heating** (e.g., annealing of deformation microstructure).
  3. **This experiment was different from the others.** It is the only one that measured *natural radiogenic ⁴He*, whose initial distribution is unknown, rather than uniformly distributed proton-induced ³He. It is also the only one measured on the quadrupole, and the only one that relies on an assumed total ⁴He (200 nccSTP, line 630).
- **Caveat on "less retentive."** At low fractional loss, D/a² ∝ f², so underestimating the total ⁴He by a factor *k* raises every ln(D/a²) by 2 ln *k*. Activation energies are unaffected. You describe 200 nccSTP as a conservative *low* estimate, so the reported yields are upper bounds, and the contrast with Leadville could be smaller than shown. Erasing the largest offset (Δ ≈ +6) would take a total of about 200·e³ ≈ 4,000 nccSTP. That is likely far beyond the other Rustenburg aliquots, but please confirm against their measured ⁴He. If it holds, one sentence makes the comparison robust.
- One more point to keep in view: this is **n = 1** deformed sample, from a different locality than the pristine one. The text should say "the fractured Rustenburg pyrite" rather than generalizing to "deformed pyrite."

### Proposed edits

**1a. Results, lines 767–777.** Keep the content but make it descriptive:
```latex
The octahedral Rustenburg pyrite is less retentive of helium than the
pyritohedral Leadville pyrite (Fig.~\ref{fig:ch3-pyrite-delta-compilation}). On the down-temperature
(retrograde) steps of heating cycles, it defines reproducible linear arrays with an apparent
activation energy of \ChThreeRustEaKcal\ $\pm$ \ChThreeRustEaKcalErr\ kcal/mol (\ChThreeRustEa\
$\pm$ \ChThreeRustEaErr\ kJ/mol; Fig.~\ref{fig:ch3-rustenburg-arrhenius}: R\textsuperscript{2} of
\ChThreeRustRtwo\ on \ChThreeRustN\ measurements), steeper than the Leadville array. No comparable
retrograde arrays are resolved in the three experiments on proton-irradiated Leadville pyrite
(Fig.~\ref{fig:ch3-sulfide-arrhenius-compilation}). The delta plot constructed with this activation
energy decreases monotonically throughout the experiment (Fig.~\ref{fig:ch3-rustenburg-delta}).
```

**1b. Fig. `ch3-rustenburg-control-fractures` caption, lines 1081–1085.** Replace the last sentence ("These pre-existing fractures are interpreted as the pathways for the short-circuit helium diffusion mechanism…") with:
```latex
These fractures likely subdivide each grain into effective diffusion domains much smaller than the
grain itself (\S\ref{ch3-compare-pyrites-discussion}).
```

**1c. Lines 1048–1056.** Change "fundamentally distinct geometries" to "distinct geometries." After "...\ChThreeLVCOEaErr\ kJ/mol." add:
```latex
That this upper envelope parallels the Leadville array but sits at higher $D/a^2$ is what would be
expected if the same bulk process operated in both samples over smaller effective domains in the
Rustenburg pyrite.
```

**1d. Replace lines 1089–1096** (the pipe/short-circuit paragraph) with:
```latex
We attribute the lower helium retentivity of the Rustenburg pyrite to a smaller effective diffusion
domain size. Its pervasive micron-scale fractures (Fig.~\ref{fig:ch3-rustenburg-control-fractures})
would subdivide each grain into domains much smaller than the grain, raising $D/a^2$ without
requiring a different migration mechanism; the Leadville grain-size experiments show the same sense
of effect (\S\ref{ch3-leadville-pyrite-sulfur-liquid-control}). A smaller domain size does not,
however, explain the steeper apparent activation energy on retrograde steps, since domains sharing
one activation energy produce retrograde arrays parallel to it. We do not attempt a mechanistic
interpretation of this feature from a single experiment. It may reflect domains with kinetics
distinct from those sampled in the Leadville pyrite, with the shallower prograde envelope flattened
by progressive exhaustion of the least-retentive domains \citep{lovera1991}; a change in the
sample during heating; or the nature of this experiment, the only one in this study to measure
natural radiogenic \textsuperscript{4}He, whose initial distribution is unknown, rather than
uniformly distributed proton-induced \textsuperscript{3}He. Step heat experiments on
proton-irradiated, deformed pyrite would distinguish these possibilities.
```
Optional, placed after line 630 or here:
```latex
Because $D/a^2 \propto f^2$ at low fractional loss, an underestimate of the total
\textsuperscript{4}He by a factor $k$ raises every $\ln(D/a^2)$ by $2\ln k$ without changing
activation energies. Removing the largest offset from the Leadville trend ($\Delta \approx 6$)
would require a total near 4000~nccSTP, about twenty times the assumed value. % [check vs other Rustenburg aliquots]
```

**1e. Conclusions, replace lines 1463–1473:**
```latex
The step heat data also indicate that deformation lowers the helium retentivity of pyrite. The
fractured Rustenburg pyrite is less retentive than the visually homogeneous, irradiated Leadville
pyrite, which we attribute to smaller effective diffusion domains, and it records a steeper apparent
activation energy on retrograde steps (\ChThreeRustEa\ $\pm$ \ChThreeRustEaErr\ vs.\
\ChThreeLVCOEa\ $\pm$ \ChThreeLVCOEaErr\ kJ/mol) whose origin cannot be resolved from one
experiment (\S\ref{ch3-compare-pyrites-discussion}). Within the Leadville suite, neither grain size
nor contact with sulfur liquid resolved a clear control beyond a surface-area effect, in which
smaller aliquots carry a larger proportion of fine pyrite dust
(\S\ref{ch3-leadville-pyrite-sulfur-liquid-control}).
```

**1f. Code comments.** The auto-generated header of `chapter3_derived_values.tex` calls the Rustenburg region "the short-circuit/pipe-diffusion fast pathway." That text comes from `Figures/prepare_ch3_regression_cache.py` / `write_chapter3_macros.py`. Change it to "Rustenburg retrograde cluster" and regenerate. After 1d, `lee1992` is no longer cited in Ch. 3 (harmless).

**1g. Figure title.** The plotted title of `Rustenburg_Pyrite_arrhenius.png` reads "Apparent **3He** Diffusivity," but this experiment measured ⁴He (the caption says ⁴He). Fix it in `fig_ch3_step_heat_regressions.py`.

---

## 1b. Leadville pyrite: remove the surface-area argument (new, 2026-12-03)

### What can be said without it

The three Leadville experiments overlap on the Arrhenius plot. The larger aliquot (BigLVCOPy230707) reaches the same apparent diffusivities at lower cumulative yields, so its delta values are lower (lines 724–728, 1105–1107). If domain size simply scaled with grain size, the larger aliquot would plot about ln 4 ≈ 1.4 units lower in ln(D/a²), and it does not. So the conservative reading is: the least-retentive domains sampled in these experiments are smaller than the grains and do not scale with grain size, and they hold a smaller share of the helium in the larger aliquot. That is a statement about the domain distribution with no mechanism attached. It replaces the "fine dust on grain surfaces / surface-area-to-volume" explanation. With one aliquot per grain size, yields below 3%, and only a factor-of-two size contrast, the data can't say more.

### Proposed edits

**Results, lines 724–728.** This is description and can stay. Optionally change "the more retentive, larger ampoule" to "the larger-grained aliquot" (it is the grains, not the ampoule, that differ in size).

**Discussion, lines 1112–1118.** Keep the first sentence (1112–1113). Replace from "These samples are only resolved by grain size…" through "…(Fig.~\ref{fig:ch3-pyrite-delta-compilation})." with:
```latex
The three experiments differ only in their delta plots. Because their Arrhenius plots overlap, the
least retentive domains sampled in these experiments do not scale with grain size, but they hold a
smaller proportion of the helium in the larger-grained aliquot. With one aliquot of each grain size
and less than 3\% of the helium released, these data do not constrain what these domains are.
```
This removes the dust/surface-area-to-volume explanation and the "Δ = 0 at twice the cumulative fractional yield" observation. That observation is the quantitative hook for the surface-area argument (a factor of two in grain size gives a factor of two in surface area to volume), so keeping it would invite readers to rebuild the argument. If you want it on record, it can stay in the Results as a bare observation.

**Section title, line 1092.** "Leadville, CO Pyrite: Evidence for a Grain Size Control?" still fits. "Leadville, CO Pyrite: Effects of Grain Size and Sulfur Liquid" is more neutral and also covers the third experiment. Keep the label either way.

**Conclusions, lines 1462–1465.** Replace "Within the Leadville suite, neither grain size nor contact with sulfur liquid resolved a clear control beyond a surface-area effect, in which smaller aliquots carry a larger proportion of fine pyrite dust (\S\ref{…})." with:
```latex
Within the Leadville suite, contact with sulfur liquid had no resolvable effect, and the
larger-grained aliquot held a smaller proportion of its helium in the least retentive domains
(\S\ref{ch3-leadville-pyrite-sulfur-liquid-control}).
```

**Knock-on check.** The Rustenburg paragraph you applied (line 1086) no longer cites the Leadville grain-size result as support, so nothing else depends on the surface-area argument. No other mention of dust or surface area appears in the chapter, SI, abstract or dissertation introduction. (The "nugget-effect model" at line 1489 is the Kidd Creek inclusion model, covered in §5.)

---

## 2. Arsenopyrite: the pyrite-armor caveat (Barton 1969)

The caveat needs to appear wherever the arsenopyrite step heat is used as evidence. I phrased the Barton (1969) prediction as you described it. **[Check which figure or reaction in Barton (1969) you want to cite, and the temperature range over which it applies.]**

**2a. Effectiveness of the ampoule method, lines 897–903.** Replace from "These experiments are not conclusive evidence…" to the end of the paragraph:
```latex
These experiments do not show that phase transformation is prevented for pyrite or arsenopyrite.
Secondary-electron imaging records surface topography rather than composition, and would not detect
a thin, conformable reaction rim. For arsenopyrite such a rim is expected: the thermochemical data of
\citet{barton1969} predict that arsenopyrite reacts with a liquid of realgar composition to form
pyrite (\S\ref{ch3-discussion-arsenopyrite}). For pyrite, the step heats are consistent with
reaction being suppressed, supporting the use of this method for helium step heat experiments.
```

**2b. Lines 152–155 (Introduction) and the SEM grid caption, lines 188–191.** "Show that encapsulation preserves the surfaces of pyrite and arsenopyrite" / "showing no evidence of decomposition" should become "show no evidence of devolatilization," with a pointer: "a thin reaction rim on arsenopyrite cannot be excluded by secondary-electron imaging (\S\ref{ch3-sem-imaging-tube-buffered-sulfides})."

**2c. Results, lines 807–817.** Append:
```latex
As discussed in \S\ref{ch3-discussion-arsenopyrite}, partial reaction of the arsenopyrite with the
realgar-composition liquid to form a pyrite rim may have biased this experiment toward higher
apparent helium retentivity.
```

**2d. Captions of Fig. `ch3-sulfide-arrhenius-compilation` (733–745) and Fig. `ch3-fo-comparison` (952–982).** Add: "Arsenopyrite data may overstate its helium retentivity (\S\ref{ch3-discussion-arsenopyrite})."

**2e. Arsenopyrite section, insert after line 1148** (before "With that caveat…"):
```latex
A more specific concern arises from the buffer itself. The thermochemical data of
\citet{barton1969} predict that arsenopyrite in contact with a liquid of realgar composition reacts
with it to form pyrite, enriching the liquid in arsenic until it is in equilibrium with
arsenopyrite. The reaction may not proceed that far: pyrite formed at the grain boundary is itself in
equilibrium with the liquid and may armor the remaining arsenopyrite. Either way, helium released
from the arsenopyrite during the experiment would have to cross a pyrite rim, which this study shows
to be highly retentive. The arsenopyrite step heat may therefore overstate the helium retentivity of
arsenopyrite, and we interpret it qualitatively only. Experiments with a buffer in equilibrium with
arsenopyrite at the experimental conditions, or backscattered-electron imaging of sectioned grains
after heating, would test this.
```
Then change "With that caveat" to "With these caveats." In lines 1153–1156 add "apparently" ("arsenopyrite apparently remained markedly more retentive…"). Replace line 1158 with:
```latex
Qualitatively, the arsenopyrite experiment plots within the range of zircon, near its most retentive
members (Fig.~\ref{fig:ch3-fo-comparison}; \citealp{guenthner2013}), although for the reasons above
this may overstate the retentivity of arsenopyrite.
```
(I checked this against the rendered Fo figure: arsenopyrite reaches about 3–4% at Fo ≈ 1–10, where most zircon curves are at 5–20%. "Comparable to the most retentive zircon" is what the figure supports. "More retentive than most zircon" is a stretch.)

**2f. Retentivity discussion, lines 907–910 and 924–947.** Make pristine pyrite the subject and arsenopyrite a qualified addition. Suggested replacement for 924–930:
```latex
On this comparison, pristine pyrite sits at the retentive extreme of the compilation, at diffusive
doses orders of magnitude beyond where the reference 1~$\mu$m single-crystal hematite domain
\citep{farley2018} has gone to completion, beyond essentially the full range spanned by zircon
\citep{guenthner2013}, and comparable to monazite \citep{farley2007}. Arsenopyrite plots at the
retentive end of the zircon range, though this experiment may overstate its retentivity
(\S\ref{ch3-discussion-arsenopyrite}).
```
In 936–947, change "sulfur-buffered, silica-encapsulated pyrite and arsenopyrite are…" to "pyrite is…". Change "treating pyrite (and, by extension, arsenopyrite) as a credible U-Th/He geochronometer" to "treating pyrite as a credible U-Th/He geochronometer". Delete the clause "notwithstanding complexities introduced by the inclusion-hosted origin of the radiogenic budget (\S…)" (§3/§5).

**2g. Conclusions, lines 1442–1455.** Proposed:
```latex
The step heat experiments show that pristine pyrite is remarkably helium-retentive against thermal
loss: cumulative fractional yields never exceeded 2\% for the Leadville pyrite, even after repeated
heating cycles up to 600\textdegree C (\S\ref{ch3-discussion-retentivity}). Placed on a common
diffusive-dose axis, pristine pyrite is comparable to monazite and more retentive than zircon,
hematite, and goethite (Fig.~\ref{fig:ch3-fo-comparison}). Arsenopyrite also appears highly
retentive, comparable to zircon, but these data may be biased toward high retentivity by the growth of
a pyrite rim during the experiment (\S\ref{ch3-discussion-arsenopyrite}). Galena and the copper
sulfides are far less retentive or could not be stabilized, and are not promising U-Th/He targets
(\S\ref{ch3-si-cu-pb-sulfides}).
```
(This drops "consistent with its lower-symmetry, arsenic-bearing structure." Once the measurement itself is suspect, a structural explanation for it is unwarranted.)

---

## 3. Kidd Creek: less focus on inclusions, remove the inclusion-size model, argue for non-diffusive loss

### A check on the new argument (please read before pasting)

To show that loss is not caused by volume diffusion, I backed out ln(D₀/a²) = 6.81 s⁻¹ from your reported Leadville Ea (199.1 kJ/mol) and Tc (294.3 °C; sphere, A = 55, 10 °C/Myr). I then computed fractional loss from a sphere held at constant temperature. Domain size is expressed relative to the least-retentive Leadville domains:

| Hold | same domains | 10× smaller | 100× smaller | 1000× smaller |
|---|---|---|---|---|
| 70 °C, 2.7 Gyr | <0.1% | <0.1% | 0.2% | 2% |
| 100 °C, 2.7 Gyr | <0.1% | 0.3% | 3% | 32% |
| 150 °C, 392 Myr | 0.6% | 6% | 50% | 100% |
| 150 °C, 2.7 Gyr | 1.5% | 15% | 92% | 100% |

(Values below ~0.03% are below the numerical floor of the calculation.)

The implication: with pristine-pyrite kinetics, domains comparable to Leadville's cannot lose meaningful helium at any plausible post-Archean temperature. But the Kidd Creek ages (465–860 Ma) are older than the ~392 Ma apatite cooling age, so most of the loss could have happened *before* ~392 Ma, when temperatures are less constrained. Domains about 100× smaller held at ~150 °C would lose most of their helium. The spongy, inclusion-riddled Kidd Creek grains (Fig. `ch3-kcpy-groundmass`) do not rule out small effective domains. Section 1 also argues that fractures shrink domains, and a reviewer will connect those two points. So the defensible claim is "loss requires either effective domains much smaller than in pristine pyrite, or a non-diffusive mechanism such as low-temperature recrystallization," not "requires a non-diffusive mechanism." The new abstract's "suggesting that helium **may** be lost… through mechanisms other than…" is fine as written. The body text should keep the same hedge.

### Proposed edits

**3a. Section title, line 1254.** Change to `\subsection{Interpretation of Kidd Creek Pyrite/Arsenopyrite Ages: Evidence for Helium Loss}` (keep the label).

**3b. Lines 1256–1266.** Keep the description, but end the paragraph at "…for sample 01-OE-69, sampled only $\sim$90 km from Kidd Creek." Replace the final clause ("…implying that this population is significantly more helium-retentive than the apatite it includes") with:
```latex
All are far younger than the $\sim$2.7~Ga host rocks \citep{hannington1999}.
```

**3c. Fig. `ch3-kiddcreek-age-th-he` (1269–1279).** This is data, so it can stay. Trim the caption to a description (delete "Both panels show the same sense of anti-correlation…" or keep it as pure observation). Your defense plan lists "Kidd Creek age vs. eU" as a re-plot. A single age-vs-eU panel here would match that and drop the Th-specific framing. Moving it to the SI is the other option.

**3d. Delete lines 1282–1351**: the two-component mixing paragraph, the inclusion-size model paragraph, Fig. `ch3-he-age-vs-inclusion-size`, and the paragraph comparing ages with the model. Replace with:
```latex
Had the Kidd Creek sulfides retained their radiogenic helium since the deposit formed, they would
give ages approaching $\sim$2.7~Ga. With one exception, they are 465--860~Ma, so most aliquots must
have lost a large fraction of their helium. The step heat kinetics of pristine pyrite make thermally
activated volume diffusion from domains of comparable size an unlikely cause: extrapolating the
Leadville pyrite array (\S\ref{ch3-sulfide-step-heat-experiments}), such domains would lose less than
2\% of their helium even if held at 150\textdegree C for 2.7~Gyr. Loss of the observed magnitude
therefore requires either effective diffusion domains roughly two orders of magnitude smaller than
those in the Leadville pyrite, which the spongy, inclusion-riddled texture of the Kidd Creek grains
(Fig.~\ref{fig:ch3-kcpy-groundmass}) does not exclude, or a loss mechanism other than thermally
activated volume diffusion, such as low-temperature recrystallization.
```
Optional, if you want to pre-empt "young apatite inclusions explain it" without the figure (one sentence, numbers from your removed model):
```latex
Apatite inclusions that retained their own helium only since regional cooling at $\sim$390~Ma would
lower bulk ages, but for the $\leq$30~$\mu$m inclusions observed a closed sulfide host would still
give ages of $\sim$1.6~Ga or older.
```

**3e. Replace lines 1353–1361** (oldest aliquot):
```latex
One aliquot, 011123KCPyST05C, gives a much older age of $1596 \pm 46$~Ma. A single old age may
reflect better helium retention in that aliquot, but it is also the expected result of incomplete
digestion of a U-Th-bearing phase; we do not interpret it further.
```

**3f. Delete lines 1363–1374** (the arsenopyrite-retentivity/As argument for ST05C). It depends on the arsenopyrite step heat, which is now suspect, and on As data you already call unreliable. **Move** the sentence about unreliable As measurements (1372–1374) into Trace Metal Analysis (after line 401). It is needed there anyway (see §6, Gympie phase identity).

**3g. Replace lines 1376–1380.** The current text argues that recrystallization is the *less* likely explanation, which contradicts the new abstract.
```latex
These data do not identify the loss mechanism. Recrystallization during regional metamorphism, the
most recent of which predates 2.6~Ga \citep{smith1993,hannington1999}, would have reset ages to near
that time rather than to 465--860~Ma, so if recrystallization is responsible, it must have occurred
later and at lower temperature.
```
Optional and speculative: you could tie this to the deposit's long-lived groundwaters (lines 296–298, `lollar2019`) as a possible medium for low-temperature, fluid-assisted recrystallization. I would leave that out unless you have something more than the coincidence.

**3h. Lines 1124–1131 (Relevance… section).** Fits the new argument. Add at the end:
```latex
The Kidd Creek ages (\S\ref{ch3-discussion-kiddcreek-ages}) indicate that sulfides can lose much of
their helium in nature even where thermal diffusion of the kind measured here should be negligible.
```

**3i. Origin of Radiogenic Helium section (1168–1214).** Combined with §5, I suggest shrinking it to a short descriptive subsection, e.g. `\subsection{Inclusions in the Dated Sulfides}`:
- Delete 1170–1181 (affinity of U/Th for pyrite, "only aliquots with inclusions returned appreciable eU," the Leadville non-radiogenic statement, and the <10 µm inclusion-size sentence that cites the deleted figure).
- Keep 1183–1195 trimmed to description: apatite inclusions in Kidd Creek, sub-6 to ~30 µm. You could drop the last sentence about apatite dominating the eU budget, which leans on the inclusion story.
- 1197–1202: keep "SEM imagery shows abundant fine, needle-like rutile inclusions and larger feldspar inclusions" (the new abstract mentions both). Delete "variable inheritance of older rutile engulfed by later sulfide may be responsible for its observed age dispersion" (§4).
- Reduce 1204–1214 to one methodological sentence:
```latex
Because the phases hosting U and Th differ between localities, digestion protocols must be adapted
to them, as was necessary here for the fine rutile in the Gympie arsenopyrite
(\S\ref{sec:ch3-experimental-methods-geochronology}).
```
- Consider merging Figs. `ch3-kcpy-groundmass`, `ch3-kcpy-aspy` and `ch3-kcpy-apatites` into one two- or three-panel figure. Three full figures on Kidd Creek inclusions keeps the visual emphasis you are trying to remove. (I saw you updated `KCPyApatites.pdf` with a mineral key this morning. That panel could carry the figure.)

---

## 4. Gympie: less geologic interpretation, scatter treated as methodological

### Correlation analysis

Data: the `Data` sheet of `geochronology_compilation_BJT.xlsx`, rows 53–64 (the 12 aliquots analyzed after the early protocol). The four `013023PVGyPy` aliquots are excluded. Age is the 1 Ra–corrected age, as in the chapter. I tested 25 variables against age with Spearman (and Pearson) correlations, for n = 12 (including 0413PyGy-4) and n = 11 (excluding it). Holm-adjusted p-values account for testing 25 variables.

**Nothing in the aliquots' chemistry predicts age.** eU, U, Th, Sm, Th/U, Sm/eU, Ti count rate per mg (a rough rutile proxy), U/Ti, Zr, As, calculated arsenopyrite fraction, Cu, Ag, Sb, the Fe-vs-balance mass anomaly, and the relative age uncertainty all have |ρ| ≤ 0.40 and p ≥ 0.22 (n = 11). The same holds with the outlier included.

**Aliquot size has a weak, non-significant association:** mass, ρ = +0.48, p = 0.13 (larger aliquots tend to be older).

**No session or leaching effect.** HCl-leached mean 253 ± 45 Ma (n = 5) vs. unleached 263 ± 28 Ma (n = 6), Mann–Whitney p = 0.93. Analysis session (4 batches): Kruskal–Wallis p = 0.52.

**One variable stands out: the size of the atmospheric correction.** Aliquots with a larger atmospheric ⁴He fraction (equivalently, higher measured ³He/⁴He) give younger ages:

| | Spearman ρ | p | Holm p |
|---|---|---|---|
| age vs. atmospheric fraction, n = 11 | −0.67 | 0.023 | 0.58 |
| age vs. atmospheric fraction, n = 12 | −0.75 | 0.005 | 0.13 |
| age vs. measured Ra, n = 11 | −0.64 | 0.035 | 0.85 |

It holds after controlling for total ⁴He (partial ρ = −0.63, p = 0.04). It also holds for the "exotic" (tube-blank Ra) corrected ages (ρ = −0.63), and weakly for the uncorrected ages (ρ = −0.40, p = 0.22). The four youngest new-protocol ages (191–235 Ma) include three of the four largest corrections (6–10% of ⁴He, vs. 2–4% for most others). However, it **does not survive the multiple-comparison correction**, and its direction is puzzling. Tube blanks have Ra = 0.59–0.90 (³He-depleted), which would make a 1 Ra correction *too small* and ages *too old* at high atmospheric fractions. The opposite is observed. The observed sense would follow from *over*-correction, for example if part of the measured ³He is not atmospheric (nucleogenic ³He from Li-bearing phases is one candidate). I would mention it as a methodological correlate and not build on it.

**The scatter is far larger than the analytical uncertainty.** For the 11 accepted ages: mean 258.3 ± 34.7 Ma (1σ), coefficient of variation 13%, median quoted 1σ about 1.1%, MSWD ≈ 145. For comparison, Durango apatite run with the same encapsulated protocol gives a CV of 4.8% (n = 10, mass > 0.5 mg), and 1.7% (n = 9) excluding the one aliquot with a large atmospheric correction (2211DApC, Ra 0.031). Gogebic hematite gives 5.9% (n = 3, outlier excluded). So "analytical scatter" in the narrow sense of counting statistics is not supported. What the data support is: *scatter well beyond the quoted analytical uncertainty and the reproducibility of the standards, not explained by any measured property of the aliquots, and plausibly methodological* (atmospheric correction for helium-poor aliquots; incomplete digestion of fine rutile; mass determination). I suggest "methodological" instead of "analytical" in the abstract.

Files: `gympie_age_correlations_n11.csv`, `gympie_age_correlations_n12.csv`, `gympie_newprotocol_working_table.csv`, `pyrite_lowT_diffusive_loss_by_domain_size.csv` (§3 table).

### Proposed edits

**4a. Results, lines 855–863** (outlier). Replace the implantation interpretation:
```latex
The twelfth, 0413PyGy-4, is a clear outlier at 623~Ma, with a \textsuperscript{4}He concentration
(68.4~ncc/mg) roughly three times that of the next most helium-rich accepted aliquot
(230628GyPyHClab, 21.65~ncc/mg; supplementary Fig.~\ref{fig:ch3-gympie-4he-outlier-si}). Its origin
is unclear: incomplete digestion of a U-Th-bearing phase or helium implanted from outside the grain
could each produce it. We exclude it from further interpretation.
```

**4b. Add at the end of the Gympie results (after line 863):**
```latex
The eleven accepted ages scatter far more than their analytical uncertainties (median $1\sigma$
$\approx$1\%; MSWD $\approx$145), and far more than replicate Durango apatite analyzed with the same
protocol, whose ages vary by 1.7\% (1$\sigma$) among aliquots $>$0.5~mg with small atmospheric
corrections (Fig.~\ref{fig:ch3-durango-age-vs-ra}).
```

**4c. Replace the discussion section, lines 1382–1427,** with:
```latex
\subsection{Arsenopyrite U-Th/He Ages for Gympie Gold Belt}

HCl leaching had no resolvable effect on age (Fig.~\ref{fig:ch3-gympie-age-vs-eu}; leached
$253 \pm 45$~Ma, n=5; unleached $263 \pm 28$~Ma, n=6), so we regard it as a harmless but unnecessary
step. Nor do the ages correlate with any measured chemical property of the aliquots (eU, U, Th, Sm,
Th/U, Zr, As, Cu, Ag, Sb, or Ti as a proxy for rutile; $|\rho| \leq 0.4$, $p \geq 0.2$, n=11) or with
analytical session. The only variable associated with age is the size of the atmospheric helium
correction: aliquots with a larger atmospheric fraction give younger ages (Spearman
$\rho = -0.67$, $p = 0.02$, n=11), although this association does not survive correction for the
number of variables tested. We therefore attribute the scatter mainly to methodological sources
that are not captured by the analytical uncertainties, likely including the atmospheric correction
for helium-poor aliquots and incomplete digestion of fine rutile inclusions, rather than to
geological events that these data can resolve.

The mean age, $258 \pm 35$~Ma (1$\sigma$), lies between the $\sim$235~Ma K/Ar age of alteration
associated with the auriferous veins \citep{holcombe1997} and the $\sim$297--307~Ma Ar/Ar ages of
regional basement cooling and plutonism \citep{little1995}. The method therefore yields ages
consistent with independent constraints at Gympie, but with too much scatter to distinguish among
these events.
```
This deletes the Carboniferous volcanic-pile argument, the ~306 Ma crystallization/metasomatism interpretation, the partial-resetting model, and the speculation about the 191 Ma aliquot and feldspar. **[Check: the abstract cites `holcombe1997, little1995` for "Ar/Ar and K/Ar ages of the country rock and the mineralized quartz veins," and Fig. `ch3-gympie-age-vs-eu` cites `cuneen1994,holcombe1997` for the 235 Ma vein age. Make the citations consistent across abstract, figure and text.]**

**4d. Geologic setting, lines 323–333.** The paragraph on the poorly dated host rocks existed to support the Carboniferous argument. Cut it to the last sentence (the ~300–310 Ma granodiorite magmatism and 297 Ma Ar/Ar hornblende ages), which the figure's reference line and 4c still use.

**4e. Line 1387** ("It is more likely that the scatter in age is related to the variable sizes and interconnectivity of inclusions…") is removed with 4c. Line 1200–1202 (rutile inheritance) is removed in 3i.

**4f. SI Fig. `ch3-gympie-4he-outlier-si` caption** (SI line 206–207): "consistent with the helium-implantation interpretation offered there" → "see main text, \S\ref{ch3-results-gympie-ages}".

**4g. Conclusions, lines 1473–1479.** Replace from "Gympie arsenopyrite ages range…":
```latex
Gympie arsenopyrite ages range from 191 to 306~Ma (mean $258 \pm 35$~Ma, 1$\sigma$, n=11;
\S\ref{ch3-results-gympie-ages}), consistent with the $\sim$235--307~Ma span of independent age
constraints, but with scatter well beyond analytical uncertainty that we attribute mainly to
methodological sources.
```

---

## 5. Remove the claim that inclusion-free sulfides are low in eU

| Location | Text | Action |
|---|---|---|
| 1170–1177 | "Pyrite in particular has very little affinity for U, Th, or Sm… only the aliquots… that host measurable U-Th-Sm-bearing accessory phases returned appreciable eU… the Leadville pyrite samples… are essentially non-radiogenic." | Delete (part of 3i). |
| 1481–1484 (Conclusions) | "Neither pyrite nor arsenopyrite itself hosts appreciable U or Th, instead relying on U-Th-Sm-bearing accessory inclusions…" | Delete with the rest of 1481–1497 (see 6, conclusions rewrite). |
| 945–947 | "notwithstanding complexities introduced by the inclusion-hosted origin of the radiogenic budget" | Delete (2f). |
| 1282–1283 | "Given the inclusion-hosted origin of radiogenic helium established above…" | Deleted in 3d. |
| `Introduction/abstract.tex` 33–35 and `Introduction/introduction.tex` 116–118 | "depend on uranium- and thorium-bearing inclusions" / "the uranium and thorium in sulfides are held by inclusions of other minerals" | See §7. |

**Proposed replacement for Conclusions, lines 1481–1497** (combines §3 and §5):
```latex
At Kidd Creek, the ages require that most aliquots lost a large fraction of their radiogenic helium.
With the kinetics measured on pristine pyrite, volume diffusion from comparable domains cannot
account for this loss at plausible temperatures; the loss therefore reflects much smaller effective
diffusion domains in these spongy, inclusion-rich grains or a non-diffusive mechanism such as
low-temperature recrystallization (\S\ref{ch3-discussion-kiddcreek-ages}). One much older aliquot
($1596 \pm 46$~Ma) rests on a single measurement and may reflect incomplete digestion.
```
And for 1499–1507, delete "but only once the identity and grain size of the actual radiogenic host phase are established… no single digestion protocol can be assumed to transfer between deposits." Replace with something like:
```latex
Together, these results support pyrite U-Th/He dating as a potential complement to Re-Os
geochronology, provided that sulfide-specific causes of helium loss, such as deformation and
recrystallization, are assessed for each sample suite.
```
**[Your call. This also answers the question of what the take-home is now that inclusions are no longer the theme.]**

---

## 6. Other changes from the new abstract that need to be carried through the chapter

1. **Order of the two parts.** The abstract now leads with the step heats and follows with dating. The Conclusions opening (lines 1434–1440) still lists dating first ("through two lenses: direct application… and a set of… step heat experiments"). Reverse the order and drop "two lenses." Results and Discussion already put the step heats first. Methods puts geochronology first; swapping §3.1 and §3.2 is optional.

2. **"More retentive than… apatite" has no support in the body.** The Fo figure compares hematite, goethite, zircon and monazite, with no apatite. Either drop "apatite" from the abstract, or add one sentence to the retentivity discussion, e.g.: "The Leadville pyrite array implies a closure temperature of \ChThreeLVCOTc\ $\pm$ \ChThreeLVCOTcErr\textdegree C (10\textdegree C/Ma), far above the $\sim$70\textdegree C typical of apatite \citep{farley2000}." **[Check the apatite Tc value against Farley (2000).]**

3. **Arsenopyrite vs. zircon is stated three different ways.** The abstract says "comparable to zircon." Line 928 says "beyond essentially the full range spanned by zircon" (said of both pyrite and arsenopyrite). Line 1158 says "more retentive than most zircon," and line 1453 says "similarly retentive to zircon." Fixed by 2e–2g.

4. **"Deformed (fractured) pyrite are less retentive… and show a higher activation energy."** There is only one such sample, and the Ea comes from retrograde steps only. Suggested abstract wording: "A fractured pyrite is less retentive than pristine pyrite and, on retrograde steps, shows a higher apparent activation energy (…) than pristine samples (…)." Note also the caveat on the assumed total ⁴He (§1).

5. **Gympie: "suggesting the method produces accurate ages for samples with simple histories."** By your own geologic setting, Gympie has a multi-event history (Permian arc volcanism, ~300–310 Ma plutonism, accretion by ~220 Ma, ~235 Ma Au veining), so "simple histories" invites pushback. "Accurate" is also hard to defend when the independent ages span 235–307 Ma. Suggested: "…yield a mean age of 258 ± 35 Ma that lies within the range of reported Ar/Ar and K/Ar ages of the country rock and mineralized quartz veins (…), with scatter well beyond analytical uncertainty that we attribute to methodological sources." This matches the analysis in §4.

6. **Is the Gympie phase arsenopyrite or pyrite?** The abstract and text say arsenopyrite. The data table groups these rows as **"Gympie Pyrite (Permo-Triassic orogenic Au)"** (`write_chapter3_geochron_tables.py`, line 357). The sample names are all "GyPy." Fig. `ch3-gympie-inclusions` says "Gympie pyrite." The spreadsheet's calculated FeAsS fraction is ≈ 0 (0.000–0.067) for 10 of the 12 new-protocol aliquots (0.23 and 0.47 for the other two), versus 0.88–0.91 for the early-protocol ones. You note that the As measurements are unreliable (lines 1372–1374), but that note sits in the Kidd Creek paragraph that 3f deletes. A reviewer will catch the mismatch. I suggest: (a) fix the table group label and the figure caption, (b) add a table footnote that "GyPy" sample names predate identification as arsenopyrite, and (c) move the As-reliability sentence into Trace Metal Analysis. **[Confirm the phase identity first.]**

7. **Kidd Creek "contain significant apatite inclusions."** "Significant" is ambiguous (abundant? statistically?). Consider "abundant."

8. **Kidd Creek recrystallization.** The abstract's mechanism directly contradicts lines 1376–1380 (fixed by 3g).

9. **Gympie rutile and feldspar.** The abstract now names both. The body describes feldspar only in the figure caption and the paragraph that 4c deletes. Keep feldspar in the inclusions paragraph (3i).

10. **Galena in the Fo figure.** SI line 88 says the galena data "are still included in Fig. `ch3-fo-comparison`," but galena is commented out of `fig_cumulative_diffusive_time.py` and is not in the figure's legend. Either restore it or fix the SI sentence.

11. **Rustenburg locality.** Your defense-deck notes say "The Rustenburg pyrite is likely Pilanesberg." This sample now carries the deformation argument, and its locality appears in Table `ch3-step-heat-tubes`, three figure captions ("Rustenburg (Bushveld Complex)") and the text. Worth settling before the chapter goes out.

12. **Leadville maximum yield: 2% or 3%?** Line 992 says <2%, line 1113 says no Leadville experiment released more than 3%, and Conclusions line 1445 (and my 2g draft) say 2%. Check against the tables and make them agree.

13. **Lines 701–704 and 909–910** speak of "remarkably high helium retentivity… for pyrite and arsenopyrite." Consider "for pyrite and, with caveats, arsenopyrite" (§2).

---

## 7. Changes outside Chapter 3

- **`Introduction/abstract.tex`, lines 31–35.** Currently: "pyrite and arsenopyrite are highly helium retentive… U-Th/He ages from the Gympie gold field and the Kidd Creek massive sulfide deposit depend on uranium- and thorium-bearing inclusions and must be interpreted locality by locality." Suggested:
```latex
Chapter~\ref{ch:sulfide} shows that pristine pyrite is among the most helium-retentive minerals
studied, comparable to monazite. U-Th/He ages from the Gympie gold field are consistent with
independent constraints, while ages from the Kidd Creek massive sulfide deposit show that sulfides
can lose helium in nature by processes other than thermal diffusion of the kind measured here.
```
- **`Introduction/introduction.tex`, lines 113–118.** "Pyrite and arsenopyrite prove highly retentive…" → pyrite-first wording with the arsenopyrite caveat. "date Mesozoic mineralization at the Gympie gold field" → "test the method at the Gympie gold field." The Gympie mean (258 Ma) is not clearly Mesozoic, and the new framing no longer claims to date mineralization. "Archean mineralization at Kidd Creek" → the ages do not date it. Replace the closing inclusion sentence with the helium-loss finding.
- **Code comments:** `prepare_ch3_regression_cache.py` / `write_chapter3_macros.py` (1f); `fig_ch3_step_heat_regressions.py` plot title (1g); `write_chapter3_geochron_tables.py` Gympie group label (§6.6).
- **Defense deck:** the storyboard's Ch3 slides probably still carry the fast-pathway and inclusion-mixing story. Worth a pass once the chapter text settles.
