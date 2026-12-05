# Chapter 3 revision plan: propagating the new abstract (2026-12-02)

Claude's changes to the chapter (all 2026-12-04): the arsenic sentences of 3f and §6.6, the Gympie "arsenopyrite" labels of §6.6, and three small wording fixes. **Updated 2026-12-04:** all line numbers, in every section, now refer to `Chapter3/Writing/HeInSulfides_Main_Body.tex` as saved on 2026-12-04 (after Ben's section deletions and all of the above) unless another file is named. Each edit names the section › subsection it sits in, and carries a status: *Applied*, *Partly applied* or *Open*. Proposed text is LaTeX, ready to paste. Bracketed notes like **[check]** mark points you should confirm before pasting.

**Added 2026-12-04 (evening):** §8 (Ken's feedback) and §9 (concision). Their line numbers refer to the same 2026-12-04 version of the chapter as the rest of this plan.

**New small issues found during the 2026-12-04 renumbering:**
- **Broken reference.** Discussion › Origin of Radiogenic Helium in Sulfides, line 1182 still cites `fig:ch3-he-age-vs-inclusion-size`, which was deleted with 3d. It will typeset as "??". Fixed by the 3i deletion of lines 1171–1182.
- *Fixed by Claude 2026-12-04:* line 725 "The more larger-grained aliquot" → "The larger-grained aliquot"; line 1265 missing full stop added; line 937 "(and, arsenopyrite with reservation)" → "(and, with reservations, arsenopyrite)".
- *Fixed by Claude 2026-12-04:* the arsenic Results statement now covers both deposits and sits at the end of Results › Arsenopyrite U-Th/He Ages from Gympie (lines 862–864); see §6.6.

Contents
1. Pyrite: drop the fast-pathway mechanism and argue for smaller domains (mostly applied)
1b. Leadville pyrite: remove the surface-area argument (new, 2026-12-03)
2. Arsenopyrite: the pyrite-armor caveat (Barton 1969)
3. Kidd Creek: less focus on inclusions, remove the inclusion-size model, argue for non-diffusive helium loss
4. Gympie: less geologic interpretation, scatter treated as methodological (includes the correlation analysis)
5. Remove the claim that inclusion-free sulfides are low in eU
6. Other changes from the new abstract that need to be carried through the chapter
7. Changes outside Chapter 3 (dissertation abstract, introduction, code comments)
8. Ken's feedback: where each note lands, Ben's decisions, and proposed fixes (added 2026-12-04)
9. Concision: shortened versions of the longest passages (added 2026-12-04)

---

## 1. Pyrite: drop the fast-pathway mechanism and argue for smaller domains

**Status 2026-12-04: 1a–1g are applied** (1f and 1g in code: the derived-values header no longer mentions the fast pathway, and `fig_ch3_step_heat_regressions.py` line 145 now titles the plot with the measured isotope). Still open:
- **Results › Sulfide Step Heat Experiments, line 774:** a stray Markdown code fence (```` ``` ````) after the Rustenburg results paragraph. LaTeX will typeset it as backticks. Delete it.
- **Conclusions, line 1361:** typo "fromone" → "from one".
- **Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites, line 1045** ends "…however the high activation energy suggests a distinct helium release mechanism." That sits a little uneasily with line 1078 in the same subsection ("We cannot confidently offer a mechanistic interpretation…"). A softer version: "…although the steep retrograde arrays require an additional, unidentified process."
- The surface-area clause in Conclusions (lines 1362–1364) was handled in §1b and is applied.
- Leftover code comment: `Chapter3/Figures/fig_fractured_pyrite_alpha_loss.py` line 16 still says "FAST short-circuit retrograde array" (harmless unless that figure is used).


### How to interpret the distinct activation energy conservatively

What the data show: the Rustenburg pyrite's *retrograde* steps form tight, parallel, steep arrays (Ea = 300.6 ± 7.3 kJ/mol, n = 5, R² = 0.998). The upper envelope of its diffusivities (the highest D/a² at each temperature) follows a shallower slope, similar to the Leadville prograde array (199.1 ± 3.5 kJ/mol) but offset to higher D/a² (Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites, lines 1034–1045; Fig. `ch3-rustenburg-arrhenius`).

- **The offset to higher D/a² fits smaller effective domains.** The same bulk process acting over smaller domains moves the Arrhenius array up without changing its slope. The pervasive micron-scale fractures (Fig. `ch3-rustenburg-control-fractures`) would subdivide each grain into such domains. The Leadville grain-size result (smaller aliquots carry more of the least-retentive material, §`ch3-leadville-pyrite-sulfur-liquid-control`) points the same way.
- **The steep retrograde slope does *not* follow from smaller domains alone.** Domains that share one activation energy produce retrograde arrays parallel to it, whatever their size. I would report it and leave it unexplained, listing the candidates without choosing among them:
  1. **The retrograde slope may be the more faithful one.** In MDD systems, prograde steps that progressively exhaust the least-retentive domains can produce apparent slopes shallower than the domains' true activation energy. Retrograde steps are less affected (cf. `lovera1991` **[check that this is the right citation for this point]**). If so, the steep value is a real property of the Rustenburg domains. That would also raise the question of why the Leadville retrogrades don't show it.
  2. **The sample may have changed during heating** (e.g., annealing of deformation microstructure).
  3. **This experiment was different from the others.** It is the only one that measured *natural radiogenic ⁴He*, whose initial distribution is unknown, rather than uniformly distributed proton-induced ³He. It is also the only one measured on the quadrupole, and the only one that relies on an assumed total ⁴He (200 nccSTP; Experimental Methods › Encapsulated Sulfide Step Heat Experiments, Helium Mass Spectrometry paragraph, line 629).
- **Caveat on "less retentive."** At low fractional loss, D/a² ∝ f², so underestimating the total ⁴He by a factor *k* raises every ln(D/a²) by 2 ln *k*. Activation energies are unaffected. You describe 200 nccSTP as a conservative *low* estimate, so the reported yields are upper bounds, and the contrast with Leadville could be smaller than shown. Erasing the largest offset (Δ ≈ +6) would take a total of about 200·e³ ≈ 4,000 nccSTP. That is likely far beyond the other Rustenburg aliquots, but please confirm against their measured ⁴He. If it holds, one sentence makes the comparison robust.
- One more point to keep in view: this is **n = 1** deformed sample, from a different locality than the pristine one. The text should say "the fractured Rustenburg pyrite" rather than generalizing to "deformed pyrite."

### Proposed edits

**1a. Results › Sulfide Step Heat Experiments, lines 766–773.** *Applied.* Keep the content but make it descriptive:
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

**1b. Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites, Fig. `ch3-rustenburg-control-fractures` caption, lines 1069–1072.** *Applied.* Replace the last sentence ("These pre-existing fractures are interpreted as the pathways for the short-circuit helium diffusion mechanism…") with:
```latex
These fractures likely subdivide each grain into effective diffusion domains much smaller than the
grain itself (\S\ref{ch3-compare-pyrites-discussion}).
```

**1c. Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites, lines 1034–1045.** *Applied* (see the open note on line 1045 above). Change "fundamentally distinct geometries" to "distinct geometries." After "...\ChThreeLVCOEaErr\ kJ/mol." add:
```latex
That this upper envelope parallels the Leadville array but sits at higher $D/a^2$ is what would be
expected if the same bulk process operated in both samples over smaller effective domains in the
Rustenburg pyrite.
```

**1d. Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites, replace the pipe/short-circuit paragraph** (now lines 1076–1081). *Applied, in a shortened version.* Proposed text:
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
Optional, *open*: place after line 629 (Experimental Methods › Encapsulated Sulfide Step Heat Experiments, Helium Mass Spectrometry paragraph) or here:
```latex
Because $D/a^2 \propto f^2$ at low fractional loss, an underestimate of the total
\textsuperscript{4}He by a factor $k$ raises every $\ln(D/a^2)$ by $2\ln k$ without changing
activation energies. Removing the largest offset from the Leadville trend ($\Delta \approx 6$)
would require a total near 4000~nccSTP, about twenty times the assumed value. % [check vs other Rustenburg aliquots]
```

**1e. Conclusions, second paragraph (now lines 1357–1364).** *Applied.* Proposed text:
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

**1f. Code comments.** *Applied.* The auto-generated header of `chapter3_derived_values.tex` calls the Rustenburg region "the short-circuit/pipe-diffusion fast pathway." That text comes from `Figures/prepare_ch3_regression_cache.py` / `write_chapter3_macros.py`. Change it to "Rustenburg retrograde cluster" and regenerate. After 1d, `lee1992` is no longer cited in Ch. 3 (harmless).

**1g. Figure title.** *Applied.* The plotted title of `Rustenburg_Pyrite_arrhenius.png` reads "Apparent **3He** Diffusivity," but this experiment measured ⁴He (the caption says ⁴He). Fix it in `fig_ch3_step_heat_regressions.py`.

---

## 1b. Leadville pyrite: remove the surface-area argument (new, 2026-12-03)

### What can be said without it

The three Leadville experiments overlap on the Arrhenius plot. The larger aliquot (BigLVCOPy230707) reaches the same apparent diffusivities at lower cumulative yields, so its delta values are lower (Results › Sulfide Step Heat Experiments, lines 722–727; Discussion › Leadville, CO Pyrite: Effects of Grain Size and Sulfur Liquid, lines 1096–1098). If domain size simply scaled with grain size, the larger aliquot would plot about ln 4 ≈ 1.4 units lower in ln(D/a²), and it does not. So the conservative reading is: the least-retentive domains sampled in these experiments are smaller than the grains and do not scale with grain size, and they hold a smaller share of the helium in the larger aliquot. That is a statement about the domain distribution with no mechanism attached. It replaces the "fine dust on grain surfaces / surface-area-to-volume" explanation. With one aliquot per grain size, yields below 3%, and only a factor-of-two size contrast, the data can't say more.

### Proposed edits

**Results › Sulfide Step Heat Experiments, lines 722–727.** *Applied* (stray "more" on line 725 fixed 2026-12-04). This is description and can stay. Optionally change "the more retentive, larger ampoule" to "the larger-grained aliquot" (it is the grains, not the ampoule, that differ in size).

**Discussion › Leadville, CO Pyrite: Effects of Grain Size and Sulfur Liquid, lines 1103–1108.** *Applied.* Keep the first sentence (1103–1104). Replace from "These samples are only resolved by grain size…" through "…(Fig.~\ref{fig:ch3-pyrite-delta-compilation})." with:
```latex
The three experiments differ only in their delta plots. Because their Arrhenius plots overlap, the
least retentive domains sampled in these experiments do not scale with grain size, but they hold a
smaller proportion of the helium in the larger-grained aliquot. With one aliquot of each grain size
and less than 3\% of the helium released, these data do not constrain what these domains are.
```
This removes the dust/surface-area-to-volume explanation and the "Δ = 0 at twice the cumulative fractional yield" observation. That observation is the quantitative hook for the surface-area argument (a factor of two in grain size gives a factor of two in surface area to volume), so keeping it would invite readers to rebuild the argument. If you want it on record, it can stay in the Results as a bare observation.

**Discussion, section title, line 1083.** *Applied* (now "Effects of Grain Size and Sulfur Liquid"). "Leadville, CO Pyrite: Evidence for a Grain Size Control?" still fits. "Leadville, CO Pyrite: Effects of Grain Size and Sulfur Liquid" is more neutral and also covers the third experiment. Keep the label either way.

**Conclusions, second paragraph, lines 1362–1364.** *Applied.* Replace "Within the Leadville suite, neither grain size nor contact with sulfur liquid resolved a clear control beyond a surface-area effect, in which smaller aliquots carry a larger proportion of fine pyrite dust (\S\ref{…})." with:
```latex
Within the Leadville suite, contact with sulfur liquid had no resolvable effect, and the
larger-grained aliquot held a smaller proportion of its helium in the least retentive domains
(\S\ref{ch3-leadville-pyrite-sulfur-liquid-control}).
```

**Knock-on check.** The Rustenburg paragraph you applied (Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites, line 1076) no longer cites the Leadville grain-size result as support, so nothing else depends on the surface-area argument. No other mention of dust or surface area appears in the chapter, SI, abstract or dissertation introduction. (The "nugget-effect model" in Conclusions, line 1388, is the Kidd Creek inclusion model, covered in §5.)

---

## 2. Arsenopyrite: the pyrite-armor caveat (Barton 1969)

The caveat needs to appear wherever the arsenopyrite step heat is used as evidence. I phrased the Barton (1969) prediction as you described it. **[Check which figure or reaction in Barton (1969) you want to cite, and the temperature range over which it applies.]**

**2a. Discussion › Effectiveness of the Ampoule Method in Stabilizing Sulfides, lines 898–903.** *Applied.* Replace from "These experiments are not conclusive evidence…" to the end of the paragraph:
```latex
These experiments do not show that phase transformation is prevented for pyrite or arsenopyrite.
Secondary-electron imaging records surface topography rather than composition, and would not detect
a thin, conformable reaction rim. For arsenopyrite such a rim is expected: the thermochemical data of
\citet{barton1969} predict that arsenopyrite reacts with a liquid of realgar composition to form
pyrite (\S\ref{ch3-discussion-arsenopyrite}). For pyrite, the step heats are consistent with
reaction being suppressed, supporting the use of this method for helium step heat experiments.
```

**2b. Introduction › Stabilizing Sulfides for Helium Step Heat Experiments: text at lines 152–155 and the Fig. `ch3-sulfide-sem-grid` caption at lines 183–195.** *Partly applied:* the caption (lines 188–189) now says "no evidence of devolatilization" and mentions the predicted pyrite rim. The text at line 154 still says "preserves the smooth surfaces of pyrite and arsenopyrite" and has no rim caveat. "Show that encapsulation preserves the surfaces of pyrite and arsenopyrite" / "showing no evidence of decomposition" should become "show no evidence of devolatilization," with a pointer: "a thin reaction rim on arsenopyrite cannot be excluded by secondary-electron imaging (\S\ref{ch3-sem-imaging-tube-buffered-sulfides})."

**2c. Results › Sulfide Step Heat Experiments, arsenopyrite paragraph, lines 806–815.** *Open.* Append:
```latex
As discussed in \S\ref{ch3-discussion-arsenopyrite}, partial reaction of the arsenopyrite with the
realgar-composition liquid to form a pyrite rim may have biased this experiment toward higher
apparent helium retentivity.
```

**2d. Captions of Fig. `ch3-sulfide-arrhenius-compilation` (Results › Sulfide Step Heat Experiments, lines 732–744) and Fig. `ch3-fo-comparison` (Discussion › Remarkable Helium Retentivity of Pyrite and Arsenopyrite, lines 943–973).** *Partly applied:* done for the Arrhenius compilation (line 744), still open for the Fo figure. Add: "Arsenopyrite data may overstate its helium retentivity (\S\ref{ch3-discussion-arsenopyrite})."

**2e. Discussion › Arsenopyrite, new paragraph** (now lines 1140–1148, before "With these caveats…"). *Applied*, with your own closing sentence (buffer with pure arsenic). Proposed text:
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
Then change "With that caveat" to "With these caveats" (*applied*, line 1150). In lines 1150–1156 add "apparently" ("arsenopyrite apparently remained markedly more retentive…"; *applied*, line 1153). Replace lines 1158–1159 with (*applied* in a variant: "within the range of the most retentive zircon"):
```latex
Qualitatively, the arsenopyrite experiment plots within the range of zircon, near its most retentive
members (Fig.~\ref{fig:ch3-fo-comparison}; \citealp{guenthner2013}), although for the reasons above
this may overstate the retentivity of arsenopyrite.
```
(I checked this against the rendered Fo figure: arsenopyrite reaches about 3–4% at Fo ≈ 1–10, where most zircon curves are at 5–20%. "Comparable to the most retentive zircon" is what the figure supports. "More retentive than most zircon" is a stretch.)

**2f. Discussion › Remarkable Helium Retentivity of Pyrite and Arsenopyrite, lines 907–910 and 924–938.** *Applied* (wording at line 937 fixed 2026-12-04). Make pristine pyrite the subject and arsenopyrite a qualified addition. Suggested replacement for 924–929:
```latex
On this comparison, pristine pyrite sits at the retentive extreme of the compilation, at diffusive
doses orders of magnitude beyond where the reference 1~$\mu$m single-crystal hematite domain
\citep{farley2018} has gone to completion, beyond essentially the full range spanned by zircon
\citep{guenthner2013}, and comparable to monazite \citep{farley2007}. Arsenopyrite plots at the
retentive end of the zircon range, though this experiment may overstate its retentivity
(\S\ref{ch3-discussion-arsenopyrite}).
```
In 931–938, change "sulfur-buffered, silica-encapsulated pyrite and arsenopyrite are…" to "pyrite is…". Change "treating pyrite (and, by extension, arsenopyrite) as a credible U-Th/He geochronometer" to "treating pyrite as a credible U-Th/He geochronometer". Delete the clause "notwithstanding complexities introduced by the inclusion-hosted origin of the radiogenic budget (\S…)" (§3/§5).

**2g. Conclusions, first results paragraph, lines 1347–1355.** *Applied.* Proposed:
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

All 3x edits are in **Discussion › Interpretation of Kidd Creek Pyrite/Arsenopyrite Ages: Evidence for Helium Loss** (lines 1255–1285) unless another section is named.

**3a. Section title, line 1255.** *Applied.* Change to `\subsection{Interpretation of Kidd Creek Pyrite/Arsenopyrite Ages: Evidence for Helium Loss}` (keep the label).

**3b. Lines 1257–1265.** *Applied* (missing full stop on line 1265 fixed 2026-12-04). Keep the description, but end the paragraph at "…for sample 01-OE-69, sampled only $\sim$90 km from Kidd Creek." Replace the final clause ("…implying that this population is significantly more helium-retentive than the apatite it includes") with:
```latex
All are far younger than the $\sim$2.7~Ga host rocks \citep{hannington1999}.
```

**3c. Fig. `ch3-kiddcreek-age-th-he`.** *Applied 2026-12-04, at Ken's request:* replaced by a single age-vs-eU panel, Fig. `ch3-kiddcreek-age-vs-eu` (lines 1268–1276; `KiddCreek_Age_vs_eU.pdf` from `plot_kidd_creek_eu()` in `fig_geochronology_ages.py`), with a purely descriptive caption. The Results reference and the discussion sentence at lines 1259–1261 now describe the eU trend instead of Th and He. Original note: this is data, so it can stay. Trim the caption to a description (delete "Both panels show the same sense of anti-correlation…" or keep it as pure observation). Your defense plan lists "Kidd Creek age vs. eU" as a re-plot. A single age-vs-eU panel here would match that and drop the Th-specific framing. Moving it to the SI is the other option.

**3d. Delete the two-component mixing paragraph, the inclusion-size model paragraph, Fig. `ch3-he-age-vs-inclusion-size`, and the paragraph comparing ages with the model.** *Partly applied:* the deletion is done, but the replacement paragraph has not been inserted, so the section currently goes from the figure straight to the ST05C outlier with no argument for helium loss. Insert it after the figure (after line 1276, before "One aliquot, 011123KCPyST05C…" at line 1278). Also note the broken reference this deletion left at line 1182 (see 3i). Replacement:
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
Optional (*open*), if you want to pre-empt "young apatite inclusions explain it" without the figure (one sentence, numbers from your removed model):
```latex
Apatite inclusions that retained their own helium only since regional cooling at $\sim$390~Ma would
lower bulk ages, but for the $\leq$30~$\mu$m inclusions observed a closed sulfide host would still
give ages of $\sim$1.6~Ga or older.
```

**3e. Oldest aliquot paragraph** (now lines 1278–1280). *Applied.* Proposed text:
```latex
One aliquot, 011123KCPyST05C, gives a much older age of $1596 \pm 46$~Ma. A single old age may
reflect better helium retention in that aliquot, but it is also the expected result of incomplete
digestion of a U-Th-bearing phase; we do not interpret it further.
```

**3f. Delete the arsenopyrite-retentivity/As argument for ST05C.** *Applied.* It depended on the arsenopyrite step heat, which is now suspect, and on As data you already call unreliable. The As-reliability point was split (2026-12-04) into a Methods sentence (Experimental Methods › U-Th/He Geochronology › Trace Metal Analysis, line 400: what As was measured for) and a Results statement covering both deposits (end of Results › Arsenopyrite U-Th/He Ages from Gympie, lines 862–864: that As is inconsistent with optical identification and Fe mass balance and is not used).

**3g. Loss-mechanism paragraph** (now lines 1282–1285). *Applied*, plus your groundwater sentence (the optional point below). The old text argued that recrystallization is the *less* likely explanation, which contradicts the new abstract.
```latex
These data do not identify the loss mechanism. Recrystallization during regional metamorphism, the
most recent of which predates 2.6~Ga \citep{smith1993,hannington1999}, would have reset ages to near
that time rather than to 465--860~Ma, so if recrystallization is responsible, it must have occurred
later and at lower temperature.
```
Optional and speculative (*applied*, line 1285): you could tie this to the deposit's long-lived groundwaters (Introduction › Geologic Setting › Kidd Creek, Ontario, Canada, lines 296–298, `lollar2019`) as a possible medium for low-temperature, fluid-assisted recrystallization. I would leave that out unless you have something more than the coincidence.

**3h. Discussion › Relevance of Helium Step Heat Data of Encapsulated, Sulfur-Buffered Sulfides in Nature, lines 1114–1121.** *Open.* Fits the new argument. Add at the end:
```latex
The Kidd Creek ages (\S\ref{ch3-discussion-kiddcreek-ages}) indicate that sulfides can lose much of
their helium in nature even where thermal diffusion of the kind measured here should be negligible.
```

**3i. Discussion › Origin of Radiogenic Helium in Sulfides (lines 1169–1215; its figures follow at 1217–1253).** *Open.* Combined with §5, I suggest shrinking it to a short descriptive subsection, e.g. `\subsection{Inclusions in the Dated Sulfides}`:
- Delete 1171–1182 (affinity of U/Th for pyrite, "only aliquots with inclusions returned appreciable eU," the Leadville non-radiogenic statement, and the <10 µm inclusion-size sentence). **This is now urgent:** line 1182 cites `fig:ch3-he-age-vs-inclusion-size`, which no longer exists, so it renders as "??".
- Keep 1184–1196 trimmed to description: apatite inclusions in Kidd Creek, sub-6 to ~30 µm. You could drop the last sentence about apatite dominating the eU budget, which leans on the inclusion story.
- 1198–1203: keep "SEM imagery shows abundant fine, needle-like rutile inclusions and larger feldspar inclusions" (the new abstract mentions both). Delete "variable inheritance of older rutile engulfed by later sulfide may be responsible for its observed age dispersion" (§4).
- Reduce 1205–1215 to one methodological sentence:
```latex
Because the phases hosting U and Th differ between localities, digestion protocols must be adapted
to them, as was necessary here for the fine rutile in the Gympie arsenopyrite
(\S\ref{sec:ch3-experimental-methods-geochronology}).
```
- *Applied differently by Claude 2026-12-05 (replaces the 2026-12-04 groundmass + aspy merge):* the arsenopyrite-twin surface image (`ch3-kidd-creek-arsenopyrite-twin`, moved out of Methods) and `ch3-kcpy-groundmass` are now panels (a) and (b) of `ch3-kcpy-surface-section`. The old labels are kept as the panel labels. `ch3-kcpy-apatites` (EDS phase map) remains a standalone figure. `ch3-kcpy-aspy` (EDS element map, `KCPyASPy.pdf`) was removed from the chapter on 2026-12-05 at Ben's request; the source file is still in `Figures/source/`. Original note: Consider merging Figs. `ch3-kcpy-groundmass` (1217–1226), `ch3-kcpy-aspy` (1228–1234) and `ch3-kcpy-apatites` (1236–1243) into one two- or three-panel figure. Three full figures on Kidd Creek inclusions keeps the visual emphasis you are trying to remove. (I saw you updated `KCPyApatites.pdf` with a mineral key this morning. That panel could carry the figure.)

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

**4a. Results › Arsenopyrite U-Th/He Ages from Gympie, lines 852–860** (outlier). *Open.* Replace the implantation interpretation:
```latex
The twelfth, 0413PyGy-4, is a clear outlier at 623~Ma, with a \textsuperscript{4}He concentration
(68.4~ncc/mg) roughly three times that of the next most helium-rich accepted aliquot
(230628GyPyHClab, 21.65~ncc/mg; supplementary Fig.~\ref{fig:ch3-gympie-4he-outlier-si}). Its origin
is unclear: incomplete digestion of a U-Th-bearing phase or helium implanted from outside the grain
could each produce it. We exclude it from further interpretation.
```

**4b. Results › Arsenopyrite U-Th/He Ages from Gympie, add after the outlier paragraph (after line 860, before the arsenic paragraph at 862–864).** *Open.*
```latex
The eleven accepted ages scatter far more than their analytical uncertainties (median $1\sigma$
$\approx$1\%; MSWD $\approx$145), and far more than replicate Durango apatite analyzed with the same
protocol, whose ages vary by 1.7\% (1$\sigma$) among aliquots $>$0.5~mg with small atmospheric
corrections (Fig.~\ref{fig:ch3-durango-age-vs-ra}).
```

**4c. Replace Discussion › Arsenopyrite U-Th/He Ages for Gympie Gold Belt, lines 1287–1332** (heading through the end of the 191 Ma paragraph, just before `\section{Conclusions}`). *Open.* Replace with:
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
This deletes the Carboniferous volcanic-pile argument, the ~306 Ma crystallization/metasomatism interpretation, the partial-resetting model, and the speculation about the 191 Ma aliquot and feldspar. **[Check: the abstract cites `holcombe1997, little1995` for "Ar/Ar and K/Ar ages of the country rock and the mineralized quartz veins," and Fig. `ch3-gympie-age-vs-eu` (caption, lines 869–876) cites `cuneen1994,holcombe1997` for the 235 Ma vein age. Make the citations consistent across abstract, figure and text.]**

**4d. Introduction › Geologic Setting › Gympie, Queensland, Australia, lines 323–333.** *Open.* The paragraph on the poorly dated host rocks existed to support the Carboniferous argument. Cut it to the last sentence (the ~300–310 Ma granodiorite magmatism and 297 Ma Ar/Ar hornblende ages), which the figure's reference line and 4c still use.

**4e. Discussion › Arsenopyrite U-Th/He Ages for Gympie Gold Belt, line 1292** ("It is more likely that the scatter in age is related to the variable sizes and interconnectivity of inclusions…") is removed with 4c. Discussion › Origin of Radiogenic Helium in Sulfides, lines 1201–1203 (rutile inheritance) is removed in 3i. *Open* (follows 4c and 3i).

**4f. SI Fig. `ch3-gympie-4he-outlier-si` caption** (`HeInSulfides_SI_body.tex`, lines 206–207). *Open.* "consistent with the helium-implantation interpretation offered there" → "see main text, \S\ref{ch3-results-gympie-ages}".

**4g. Conclusions, third paragraph, lines 1372–1378.** *Open.* Replace from "Gympie arsenopyrite ages range…":
```latex
Gympie arsenopyrite ages range from 191 to 306~Ma (mean $258 \pm 35$~Ma, 1$\sigma$, n=11;
\S\ref{ch3-results-gympie-ages}), consistent with the $\sim$235--307~Ma span of independent age
constraints, but with scatter well beyond analytical uncertainty that we attribute mainly to
methodological sources.
```

---

## 5. Remove the claim that inclusion-free sulfides are low in eU

| Location | Text | Action | Status |
|---|---|---|---|
| Discussion › Origin of Radiogenic Helium in Sulfides, 1171–1178 | "Pyrite in particular has very little affinity for U, Th, or Sm… only the aliquots… that host measurable U-Th-Sm-bearing accessory phases returned appreciable eU… the Leadville pyrite samples… are essentially non-radiogenic." | Delete (part of 3i). | Open |
| Conclusions, fourth paragraph, 1380–1383 | "Neither pyrite nor arsenopyrite itself hosts appreciable U or Th, instead relying on U-Th-Sm-bearing accessory inclusions…" | Delete with the rest of 1380–1396 (see conclusions rewrite below). | Open |
| Discussion › Remarkable Helium Retentivity of Pyrite and Arsenopyrite | "notwithstanding complexities introduced by the inclusion-hosted origin of the radiogenic budget" | Delete (2f). | Applied |
| Discussion › Interpretation of Kidd Creek Pyrite/Arsenopyrite Ages… | "Given the inclusion-hosted origin of radiogenic helium established above…" | Deleted in 3d. | Applied |
| `Introduction/abstract.tex` 33–35 and `Introduction/introduction.tex` 116–118 | "depend on uranium- and thorium-bearing inclusions" / "the uranium and thorium in sulfides are held by inclusions of other minerals" | See §7. | Open |

**Proposed replacement for Conclusions, fourth paragraph, lines 1380–1396** (combines §3 and §5; *open*):
```latex
At Kidd Creek, the ages require that most aliquots lost a large fraction of their radiogenic helium.
With the kinetics measured on pristine pyrite, volume diffusion from comparable domains cannot
account for this loss at plausible temperatures; the loss therefore reflects much smaller effective
diffusion domains in these spongy, inclusion-rich grains or a non-diffusive mechanism such as
low-temperature recrystallization (\S\ref{ch3-discussion-kiddcreek-ages}). One much older aliquot
($1596 \pm 46$~Ma) rests on a single measurement and may reflect incomplete digestion.
```
And for the closing paragraph of Conclusions, lines 1398–1406 (*open*), delete "but only once the identity and grain size of the actual radiogenic host phase are established… no single digestion protocol can be assumed to transfer between deposits." Replace with something like:
```latex
Together, these results support pyrite U-Th/He dating as a potential complement to Re-Os
geochronology, provided that sulfide-specific causes of helium loss, such as deformation and
recrystallization, are assessed for each sample suite.
```
**[Your call. This also answers the question of what the take-home is now that inclusions are no longer the theme.]**

---

## 6. Other changes from the new abstract that need to be carried through the chapter

1. **Order of the two parts.** *Open.* The abstract now leads with the step heats and follows with dating. The Conclusions opening paragraph (lines 1336–1345) still lists dating first ("through two lenses: direct application… and a set of… step heat experiments"). Reverse the order and drop "two lenses." Results and Discussion already put the step heats first. Methods puts geochronology first; swapping §3.1 and §3.2 is optional.

2. **"More retentive than… apatite" has no support in the body.** The Fo figure compares hematite, goethite, zircon and monazite, with no apatite. Either drop "apatite" from the abstract, or add one sentence to Discussion › Remarkable Helium Retentivity of Pyrite and Arsenopyrite (e.g., at the end of the paragraph ending line 938), e.g.: "The Leadville pyrite array implies a closure temperature of \ChThreeLVCOTc\ $\pm$ \ChThreeLVCOTcErr\textdegree C (10\textdegree C/Ma), far above the $\sim$70\textdegree C typical of apatite \citep{farley2000}." **[Check the apatite Tc value against Farley (2000).]**

3. **Arsenopyrite vs. zircon is stated three different ways.** *Applied (resolved).* The abstract says "comparable to zircon." The chapter now says "retentive end of the zircon range" (Discussion › Remarkable Helium Retentivity…, line 927), "within the range of the most retentive zircon" (Discussion › Arsenopyrite, line 1158) and "comparable to zircon" (Conclusions, line 1352). These are consistent.

4. *(Chapter abstract, `HeInSulfides_abstract.tex`.)* **"Deformed (fractured) pyrite are less retentive… and show a higher activation energy."** There is only one such sample, and the Ea comes from retrograde steps only. Suggested abstract wording: "A fractured pyrite is less retentive than pristine pyrite and, on retrograde steps, shows a higher apparent activation energy (…) than pristine samples (…)." Note also the caveat on the assumed total ⁴He (§1).

5. *(Chapter abstract, `HeInSulfides_abstract.tex`.)* **Gympie: "suggesting the method produces accurate ages for samples with simple histories."** By your own geologic setting, Gympie has a multi-event history (Permian arc volcanism, ~300–310 Ma plutonism, accretion by ~220 Ma, ~235 Ma Au veining), so "simple histories" invites pushback. "Accurate" is also hard to defend when the independent ages span 235–307 Ma. Suggested: "…yield a mean age of 258 ± 35 Ma that lies within the range of reported Ar/Ar and K/Ar ages of the country rock and mineralized quartz veins (…), with scatter well beyond analytical uncertainty that we attribute to methodological sources." This matches the analysis in §4.

6. **Is the Gympie phase arsenopyrite or pyrite?** The abstract and text say arsenopyrite. *Mostly applied 2026-12-04:* the table group label (in `write_chapter3_geochron_tables.py`, regenerated), the table caption, and the Fig. `ch3-gympie-inclusions` caption now say "arsenopyrite", and the arsenic statement covers both deposits. Also done: the Gympie plot titles in `fig_geochronology_ages.py` (figures re-rendered), and every Kidd Creek label (table group headings and caption, plot titles and legends, the three BSE figure captions, and two sentences in Discussion › Origin of Radiogenic Helium in Sulfides) now reads "pyrite/arsenopyrite" or "sulfide". Still open: the table footnote in (b). Original note: the data table grouped these rows as **"Gympie Pyrite (Permo-Triassic orogenic Au)"** (`write_chapter3_geochron_tables.py`, line 357). The sample names are all "GyPy." Fig. `ch3-gympie-inclusions` (Discussion › Origin of Radiogenic Helium in Sulfides, caption line 1248) says "Gympie pyrite." The spreadsheet's calculated FeAsS fraction is ≈ 0 (0.000–0.067) for 10 of the 12 new-protocol aliquots (0.23 and 0.47 for the other two), versus 0.88–0.91 for the early-protocol ones. A reviewer will catch the mismatch. I suggest: (a) fix the table group label and the figure caption (*open*), (b) add a table footnote that "GyPy" sample names predate identification as arsenopyrite (*open*), and (c) move the As-reliability statement out of the Kidd Creek discussion (*applied* 2026-12-04: Methods line 400; Results lines 862–864, at the end of the Gympie ages subsection, naming both deposits). **[Confirm the phase identity first.]**

7. *(Chapter abstract, `HeInSulfides_abstract.tex`.)* **Kidd Creek "contain significant apatite inclusions."** "Significant" is ambiguous (abundant? statistically?). Consider "abundant."

8. **Kidd Creek recrystallization.** *Applied (resolved).* The abstract's mechanism contradicted the old loss-mechanism paragraph, now replaced (Discussion › Interpretation of Kidd Creek Pyrite/Arsenopyrite Ages…, lines 1282–1285; 3g).

9. **Gympie rutile and feldspar.** *Open.* The abstract now names both. The body describes feldspar only in the Fig. `ch3-gympie-inclusions` caption (line 1249) and in the 191 Ma paragraph that 4c deletes (Discussion › Arsenopyrite U-Th/He Ages for Gympie Gold Belt, lines 1329–1332). Add feldspar to the Gympie inclusions paragraph (Discussion › Origin of Radiogenic Helium in Sulfides, lines 1198–1203; 3i).

10. **Galena in the Fo figure.** *Possibly resolved.* SI line 88 (`HeInSulfides_SI_body.tex`) says the galena data "are still included in Fig. `ch3-fo-comparison`." `fig_cumulative_diffusive_time.py` now lists galena among the plotted step heats; confirm it appears in the rendered figure's legend.

11. **Rustenburg locality.** *Open.* Your defense-deck notes say "The Rustenburg pyrite is likely Pilanesberg." This sample now carries the deformation argument, and its locality appears in Table `ch3-step-heat-tubes` (Experimental Methods › Encapsulated Sulfide Step Heat Experiments, line 514), figure captions (e.g., "Rustenburg (Bushveld Complex)," Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites, line 1069) and the text. Worth settling before the chapter goes out.

12. **Leadville maximum yield: 2% or 3%?** *Open.* Discussion › Inferring Bulk Helium Migration Behavior from Low Fractional Yields, line 983 says <2%. Discussion › Leadville, CO Pyrite: Effects of Grain Size and Sulfur Liquid, lines 1103–1104 and 1108 say no Leadville experiment released more than 3%. Conclusions, line 1348 says 2%. Check against the tables and make them agree.

13. **Results › Sulfide Step Heat Experiments, lines 700–703, and Discussion › Remarkable Helium Retentivity of Pyrite and Arsenopyrite, lines 907–910**, speak of "remarkably high helium retentivity… for pyrite and arsenopyrite." *Partly applied:* line 908 now reads "pyrite (and to a lesser extent, arsenopyrite)," but line 701 is unchanged. Consider "for pyrite and, with caveats, arsenopyrite" (§2).

---

## 7. Changes outside Chapter 3

*All open; line numbers re-checked 2026-12-04 and unchanged.*

- **`Introduction/abstract.tex`, lines 31–35.** Currently: "pyrite and arsenopyrite are highly helium retentive… U-Th/He ages from the Gympie gold field and the Kidd Creek massive sulfide deposit depend on uranium- and thorium-bearing inclusions and must be interpreted locality by locality." Suggested:
```latex
Chapter~\ref{ch:sulfide} shows that pristine pyrite is among the most helium-retentive minerals
studied, comparable to monazite. U-Th/He ages from the Gympie gold field are consistent with
independent constraints, while ages from the Kidd Creek massive sulfide deposit show that sulfides
can lose helium in nature by processes other than thermal diffusion of the kind measured here.
```
- **`Introduction/introduction.tex`, lines 113–118.** "Pyrite and arsenopyrite prove highly retentive…" → pyrite-first wording with the arsenopyrite caveat. "date Mesozoic mineralization at the Gympie gold field" → "test the method at the Gympie gold field." The Gympie mean (258 Ma) is not clearly Mesozoic, and the new framing no longer claims to date mineralization. "Archean mineralization at Kidd Creek" → the ages do not date it. Replace the closing inclusion sentence with the helium-loss finding.
- **Code comments:** `prepare_ch3_regression_cache.py` / `write_chapter3_macros.py` (1f, *applied*); `fig_ch3_step_heat_regressions.py` plot title (1g, *applied*); `write_chapter3_geochron_tables.py` line 357, Gympie group label (§6.6, *open*); `fig_fractured_pyrite_alpha_loss.py` line 16, "FAST short-circuit" docstring (*open*, minor).
- **Defense deck:** the storyboard's Ch3 slides probably still carry the fast-pathway and inclusion-mixing story. Worth a pass once the chapter text settles.

---

## 8. Ken's feedback (added 2026-12-04)

Ken's notes were written in reading order, so some ask for things the chapter delivers later, and some are already covered by §§1–7. Each item below gives the location (section path and line numbers in `HeInSulfides_Main_Body.tex` as saved 2026-12-04), Ben's decision where he has made one, and a proposed fix: rewrite, move, or do nothing. Several fixes are folded into the concision rewrites of §9, which is noted where it applies.

| # | Ken's note | Where | Decision / proposal | Status |
|---|---|---|---|---|
| 1 | "4He overspray" → peak tailing; just say abundance sensitivity is adequate | Methods › Encapsulated Sulfide Step Heat Experiments, Helium Mass Spectrometry, lines 608–612 | Rewrite (8.1; included in 9.6) | Open |
| 3 | 6% (2σ) reproducibility of isotope dilution | Same subsection, Rustenburg paragraph, lines 634–637 | **Ben: delete the detail entirely** (8.2; included in 9.6) | Open |
| — | Plot age vs eU | Fig. `ch3-gogebic-he-vs-eu`, lines 408–422 | Replot (8.3) | Open |
| — | Quartz in Gogebic outlier? Incomplete recovery | Methods › U-Th/He Geochronology › Trace Metal Analysis, lines 403–406; caption lines 411–420 | Rewrite (8.3) | Partly applied (text says "incompletely digested"; caption unchanged) |
| — | "This section needs to be made more clear" | Unspecified | Best guess: Trace Metal Analysis; restructured in 9.9 | Open |
| 5 | Why realgar? | Introduction › Stabilizing Sulfides…, lines 131–134; Methods, Encapsulation, lines 555–558 | Add rationale (8.4) | Open |
| 6 | Fuse the Rustenburg pyrite? | Methods, Helium Mass Spectrometry, line 629 (`\hl{}`) | **Ben: fusion is queued but unlikely before the final version; remove the highlight** (8.5) | Open |
| 8 | Captions should not tell the story | All long captions | Shortened captions (8.6) | Open |
| — | Table 3.6 caption too detailed | `tab:ch3-main-geochron` (generated) | Short caption (8.7) | Open |
| 9 | He in ncc, not ncc/g | Same table, plus SI tables | Change column (8.7) | Open |
| 10 | No evidence U, Th are low in sulfides; eU ~1 ppm is high; "science by assertion" | Discussion › Origin of Radiogenic Helium in Sulfides, lines 1171–1182; Conclusions, lines 1380–1383 | Delete (§5, 3i) plus four further assertions (8.8) | Open |
| — | Fig. 3.15 caption: "dominant host of the aliquots' U-Th-Sm budget" | Fig. `ch3-kcpy-aspy` caption, line 1232 | Delete the clause (8.8) | Applied 2026-12-04; the standalone `ch3-kcpy-aspy` caption (2026-12-05) still omits it |
| — | "non-radiogenic" is not a helpful term | Line 1178 (only instance) | Deleted with §5 / 3i | Open |
| 11 | Implantation at grain margin implausible for large crystals | Results › Arsenopyrite U-Th/He Ages from Gympie, lines 855–859 | Already replaced by 4a; Ken's point supports it (8.9) | Open |
| — | "Excess helium" problem; pre-irradiation ³He/⁴He? | — | **Ben: measured for Kidd Creek and Franklin (already reported), not Gympie; no action needed** (8.10) | Closed |
| 14 | Dial down the positivity | Conclusions, closing paragraph, lines 1398–1406 | Stronger rewrite than §5 (8.11) | Open |

### 8.1 Peak tailing, not "overspray" (Ken #1)

**Where.** Methods › Encapsulated Sulfide Step Heat Experiments, Helium Mass Spectrometry, lines 608–612: "Additionally, an electron multiplier monitored atomic mass 3.5 to detect 4He overspray. 4He signals were near-blank for all experiments of irradiated samples, and no attempt is made here to interpret those data. 4He overspray likewise did not affect 3He signals." Ken's "two sections" are these two sentences; I found no other active use of "overspray" in Chapters 1–3 (only in archived Chapter 2 files).

**Replace with:**
```latex
We determined that the Helix-MC-Plus\textsuperscript{10K} has adequate abundance sensitivity to
completely separate \textsuperscript{3}He from \textsuperscript{4}He. \textsuperscript{4}He signals
were near blank for all experiments on irradiated samples and are not interpreted here.
```
This is built into the shortened Helium Mass Spectrometry paragraph in 9.6.

### 8.2 The 6% reproducibility (Ken #3)

**Ben's decision:** remove the detail. **Where:** lines 634–637, the sentence "A standard gas with a known amount of 4He was measured before and after the experiment, to monitor drift in the relative sensitivities of 3He and 4He and to estimate reproducibility, which was about 6\% (2$\sigma$)." Delete the whole sentence. The replacement paragraph is in 9.6. Nothing else in the chapter cites this number. Line 689–691 ("analytical uncertainties… are greatly exceeded by the uncertainties due to the permeation lag") still holds and can stay.

### 8.3 Gogebic hematite: age vs eU, incomplete recovery (Ken's unnumbered notes)

**Which figure.** "This figure would make more sense if you plot age vs eU" most plausibly means Fig. `ch3-gogebic-he-vs-eu` (lines 408–422), because Ken's next note is on its caption. **[Ben: confirm; the alternative is the Durango age-vs-Ra figure.]**

**Replot** age vs eU (in `fig_gogebic_hematite_eu.py`), with horizontal lines at 453 and 579 Ma and the outlier marked. The mass-anomaly colouring is then unnecessary. New caption:
```latex
\caption{U-Th/He ages vs.\ eU of Gogebic (MI-43) hematite aliquots analyzed with the Gympie
arsenopyrite. Horizontal lines mark published ages of 453~Ma (U-Th/\textsuperscript{21}Ne;
\citealp{farleymckeon2015}) and 579~Ma \citep{hofmann2020}. Uncertainties are 2$\sigma$.}
```

**Text, lines 403–406.** The text now says "incompletely digested." I checked the spreadsheet (`Data` sheet, row 92). Ken is partly right, but sample loss alone doesn't explain the outlier:
- The Fe-derived mass of 041323MG16b is 0.31 mg against a weighed 0.49 mg, 37% lower. So Fe was under-recovered, which supports Ken: part of the sample did not make it into the analyzed solution. (The caption's "59%" is the same deficit expressed relative to the Fe-derived mass.)
- But its eU is 2.17 ppm against 8.8–12.2 ppm for the other seven Gogebic aliquots. Losing 37% of the sample would lower eU (per weighed mass) only to about 63% of normal. Even normalized to the Fe-derived mass, its eU is about 3.5 ppm, a third of the others. So U was lost relative to Fe as well.
- For comparison, 041323MG16a also has a 19% Fe deficit (0.37 vs 0.46 mg) and gives an acceptable age.

So the defensible statement is that U and Fe were both under-recovered, U more so, and the aliquot is excluded. Replace lines 403–406 with:
```latex
The Gogebic Iron Range hematite standard \citep{farleymckeon2015} was carried through the same
Parr-vessel digestion as the Gympie arsenopyrite, as a check on recovery of U, Th and Fe. Except for
one aliquot, the Gogebic ages fall between two published ages for this hematite, 453~Ma
(U-Th/\textsuperscript{21}Ne, aliquot MI-45; \citealp{farleymckeon2015}) and 579~Ma (U-Th/He,
aliquot MI-43; \citealp{hofmann2020}) (Fig.~\ref{fig:ch3-gogebic-he-vs-eu}). The exception,
041323MG16b, gives an age above 1.5~Ga. Its helium content is similar to the other aliquots but its
eU is about one fifth of theirs. Its Fe-derived mass is also 37\% lower than its weighed mass, so
part of the aliquot was not recovered after helium analysis; U was depleted further still, even
relative to Fe. We exclude this aliquot.
```
Also update the generator's comment `# 041323MG16b, >1.5 Ga, interpreted U loss` in `write_chapter3_geochron_tables.py`.

### 8.4 Why realgar? (Ken #5)

The reason is not given anywhere in the chapter, before or after Ken's note. Add it where sulfur buffering of pyrite is explained, Introduction › Stabilizing Sulfides for Helium Step Heat Experiments, after line 134 ("…stabilizing the pyrite against thermal decomposition."):
```latex
Arsenopyrite decomposes by losing arsenic as well as sulfur, so a sulfur buffer alone does not
stabilize it. We therefore encapsulated arsenopyrite with crystalline realgar (AsS), which supplies
both arsenic and sulfur. A liquid of realgar composition is nonetheless not in equilibrium with
arsenopyrite at our experimental conditions (\S\ref{ch3-discussion-arsenopyrite}).
```
**[Ben: confirm this was the reasoning.]** I removed my earlier claim about what pure sulfur would do, since Discussion › Arsenopyrite (lines 1140–1148) already makes the Barton (1969) argument and now recommends a pure-arsenic buffer. The Methods sentence at lines 557–558 can then stay as is.

### 8.5 Fusing the Rustenburg pyrite (Ken #6)

**Ben's decision:** fusion is queued but unlikely before the final version; remove the highlight. **Line 629.** Replace with:
```latex
The total \textsuperscript{4}He content of the Rustenburg pyrite was not measured. We assume
200~nccSTP, a conservatively low estimate based on the measured \textsuperscript{4}He of other
Rustenburg pyrite aliquots.
```
Because Ken called this "very important," I'd also add the §1 bounding sentence (§1, item 1d "Optional") so a reader can see the assumption doesn't drive the conclusion: at low fractional loss, an underestimate of the total by a factor k raises every ln(D/a²) by 2 ln k without changing activation energies, and erasing the offset from the Leadville trend would need ~4,000 nccSTP. **[Check against the other Rustenburg aliquots' ⁴He before stating the factor of ~20.]**

### 8.6 Short figure and table captions (Ken #8)

Ken's rule: a caption says what is plotted and what the symbols mean; everything else goes in the text. For each long caption: a short version, and where its removed content goes. "Already in text" means nothing needs moving.

**Fig. `ch3-vacuum-decomposition` (lines 119–126):**
```latex
\caption{Pyrite breakdown in early vacuum step heats. (a) Copper packet recovered after a vacuum
step heat, corroded where it reacted with the pyrite. (b) Secondary-electron image of reaction
residue from the packet (KCPyST05; maximum temperature 315\textdegree C).}
```
Move to text, end of the paragraph at lines 98–102: "In one experiment that reached only 315\textdegree C, decomposition was pervasive and coincided with a sharp increase in helium release above 300\textdegree C."

**Fig. `ch3-fes-fs2-t` (lines 139–148):**
```latex
\caption{Pyrite stability in $\log_{10} f_{\mathrm{S_2}}$--temperature space, adapted from
\citet{toulminbarton1964}. Upper curve: liquid-sulfur saturation \citep{mcbride2002}; lower curve:
pyrite--pyrrhotite boundary; dashed curves: pyrrhotite isopleths labelled by $N_{\mathrm{FeS}}$. The
red line marks the 300--600\textdegree C range of the step heats along liquid-sulfur saturation.}
```
Move to text (lines 131–134): vacuum conditions lie far below the pyrite stability field. The 747 °C invariant point can be dropped.

**Fig. `ch3-sulfide-sem-grid` (lines 183–195):**
```latex
\caption{Secondary-electron images of pyrite, arsenopyrite and marcasite before heating (control)
and after heating at 400\textdegree C for at least 4~h, buffered (fused sulfur; realgar for
arsenopyrite) and unbuffered (pyrite in air, arsenopyrite in a sealed silica capsule, marcasite in
vacuum). Methods in \S\ref{sem-imaging-of-buffered-and-decomposed-sulfides}.}
```
The interpretation is already in Discussion › Effectiveness of the Ampoule Method (lines 885–903), including the new reaction-rim caveat, so the caption's description and the sentences added at line 189 can go. **[Ben: the buffered pyrite and marcasite images are `LVPy_buff_600_8Hr…` and `Marc_buff_600_8Hr…`, but the caption and SI say 400 °C. Check which is right.]**

**Fig. `ch3-kidd-creek-arsenopyrite-twin` (lines 353–355):**
```latex
\caption{Secondary-electron image of twinned arsenopyrite crystals ($>$1~cm) from Kidd Creek
sample ST05, extracted with a hammer and chisel.}
```
The point that extraction preserved crystal faces can go in Sample Preparation (line 341) in a clause, or be dropped. Consider whether this figure is needed at all.

**Fig. `ch3-durango-age-vs-ra` (lines 372–378):**
```latex
\caption{Atmosphere-corrected ages of encapsulated Durango apatite vs.\ measured
\textsuperscript{3}He/\textsuperscript{4}He (Ra). The line marks the accepted age of 32.1~Ma
\citep{farley2000}.}
```
Move to Helium Analysis: the weighted mean of aliquots >0.5 mg (32.1 ± 0.2 Ma). The rest is already in the text (and in the shortened 9.9).

**Fig. `ch3-gogebic-he-vs-eu`:** see 8.3.

**Table `tab:ch3-step-heat-tubes` (lines 452–462):**
```latex
\caption{Encapsulated sulfide step heat experiments. $^*$No steps constrain the permeation lag;
these experiments are discussed qualitatively in the Supplementary Information
(\S\ref{ch3-si-cu-pb-sulfides}).}
```
The instruments are already described in Helium Mass Spectrometry.

**Step heat data tables** (`chapter3_stepheat_tables.tex`, generated by `write_chapter3_stepheat_tables.py`; six captions, each ~120 words). One template:
```latex
\caption{$^3$He step heat data for [sample description] ([sample ID]). Only steps with
$\lambda t \geq 4$ are listed; bounds as in \S\ref{sec:ch3-analytical-methods}.}
```
The column definitions are in the headers, and which figure plots them is said in the text.

**Fig. `ch3-sulfide-arrhenius-compilation` (lines 732–744):**
```latex
\caption{Apparent \textsuperscript{3}He diffusivities of the three Leadville pyrite experiments
and the arsenopyrite experiment. Error bars: permeation-lag uncertainty; arrows: unconstrained lower
bounds (\S\ref{sec:ch3-analytical-methods}). Line: regression to LVCOPy230630.}
```
Move to Results (line 717): that this line is the reference for all three Leadville experiments and for arsenopyrite. The arsenopyrite caveat (line 744) belongs in the text, where 2c puts it.

**Fig. `ch3-pyrite-delta-compilation` (lines 751–762):**
```latex
\caption{Delta plot, $\Delta = \ln(D/a^2)_\mathrm{meas} - \ln(D/a^2)_\mathrm{ref}$, vs.\ cumulative
helium yield for the four pyrite experiments, referenced to the LVCOPy230630 regression
(Fig.~\ref{fig:ch3-sulfide-arrhenius-compilation}).}
```
The Leadville description is already in Results (lines 722–727). Move "Δ up to +6 at low cumulative yield, decreasing toward 0" to the Rustenburg results paragraph (lines 766–773).

**Fig. `ch3-rustenburg-arrhenius` (lines 779–788):**
```latex
\caption{Apparent \textsuperscript{4}He diffusivities of the Rustenburg pyrite. Highlighted points
are the retrograde steps used in the regression (line).}
```

**Fig. `ch3-rustenburg-delta` (lines 795–802):**
```latex
\caption{Delta plot for the Rustenburg pyrite, referenced to its retrograde regression
(Fig.~\ref{fig:ch3-rustenburg-arrhenius}).}
```
Move to Results (line 773): "…decreases monotonically from about +5.5 to about −3.5."

**Fig. `ch3-gympie-age-vs-eu` (lines 869–876):**
```latex
\caption{U-Th/He ages vs.\ eU of the eleven accepted Gympie arsenopyrite aliquots, by HCl
leaching. Lines mark the 235~Ma K/Ar age of vein alteration \citep{holcombe1997} and the 307~Ma
Ar/Ar age of regional plutonism \citep{little1995}.}
```
Exclusions are already explained in Results. Make the vein-age citation match §4c.

**Fig. `ch3-fo-comparison` (lines 943–973, ~250 words):**
```latex
\caption{Cumulative fractional helium yield vs.\ cumulative diffusive time (Fourier number,
referenced to a 1~$\mu$m single-crystal hematite domain; \citealp{farley2018}) for step heats of
pyrite and arsenopyrite (this study), polycrystalline hematite \citep{farleyflowers2012,farleymckeon2015},
vacuum-degassed goethite \citep{monteiro2017,farley2024}, hydrothermally degassed goethite
(Chapter~\ref{ch:goethite}), zircon \citep{guenthner2013} and monazite \citep{farley2007}. The
dashed curve is the yield curve of the reference domain.}
```
Move to the text (the Fourier-number paragraph, shortened in 9.10): why ³He and ⁴He experiments can share the axis. Add the §2d arsenopyrite caveat to the text there, not the caption.

**Fig. `ch3-rustenburg-control-fractures` (lines 1069–1072):**
```latex
\caption{Secondary-electron image of unheated Rustenburg pyrite showing micron-scale fractures.}
```
The interpretation is already in the paragraph at lines 1076–1081.

**Inclusion figures** (lines 1217–1253). *Superseded for the three Kidd Creek figures (2026-12-05):* `ch3-kcpy-groundmass` is now panel (b) of `ch3-kcpy-surface-section`, with the twin surface image as panel (a); its caption is new. The `ch3-kcpy-aspy` and `ch3-kcpy-apatites` captions now say "EDS element map" and "EDS phase map", since neither is a BSE image.
```latex
% ch3-kcpy-groundmass
\caption{Backscattered-electron image of Kidd Creek pyrite/arsenopyrite (ST05) in cross-section,
showing abundant inclusions, predominantly apatite.}
% ch3-kcpy-aspy (Ken's Fig. 3.15)
\caption{Backscattered-electron image of Kidd Creek pyrite/arsenopyrite with apatite inclusions.}
% ch3-kcpy-apatites
\caption{Backscattered-electron image of apatite inclusions in Kidd Creek pyrite/arsenopyrite.}
% ch3-gympie-inclusions
\caption{Backscattered-electron image of Gympie arsenopyrite with needle-like rutile and blocky
feldspar inclusions.}
```
This removes Ken's Fig. 3.15 assertion and "Ineffective rutile digestion is implicated…" (lines 1250–1251). The apatite size range is already in the text (lines 1190–1192). Merging the three Kidd Creek figures into one (3i) would save further space.

**Fig. `ch3-kiddcreek-age-vs-eu` (lines 1271–1275):** already short; fine.

**SI:** shorten `fig:ch3-gympie-4he-outlier-si` (SI lines 201–207) to "Ages vs. ⁴He content of the newer-protocol Gympie arsenopyrite aliquots, including the excluded outlier 0413PyGy-4." The SI tables' captions (`tab:ch3-main-geochron-trace`, `tab:ch3-si-geochron`) can take the same treatment as 8.7.

### 8.7 Table 3.6: shorter caption and helium per gram (Ken #9)

Table 3.6 is `tab:ch3-main-geochron`, written by `build_main_table()` in `Figures/write_chapter3_geochron_tables.py`. Its caption is ~230 words.

**Caption.** Replace the caption string with:
```latex
U-Th/He results for Kidd Creek pyrite/arsenopyrite, Gympie arsenopyrite, and the Durango apatite and
Gogebic hematite standards analyzed with them. Uncertainties are 2$\sigma$. Ages are corrected for
atmospheric helium assuming 1~Ra (\S\ref{ch3-geochron-helium-methods}). `--': below detection or
not measured. Cu, As, Ag and Sb are in Table~\ref{tab:ch3-main-geochron-trace}; other localities in
Table~\ref{tab:ch3-si-geochron}.
```
The footnotes already define * and †. Drop `ROUNDING_CAPTION`.

**Helium per gram.** The spreadsheet's per-mass column (`'4He ncc/mg meas.'`, index 2) is the *measured*, not atmosphere-corrected, value. I'd report atmosphere-corrected ⁴He per gram, computed from column 17 ('1Ra atm-corrected 4He (ncc)') divided by mass (column 1), in ncc/g or nmol/g, because it is the quantity the age is computed from. Code: add `he4corr=17` to `COLS`; in `data_row_main` and `data_row_full` replace `fmt(g(row,'he4'), …)` with the per-gram value; change `('$^4$He', '(ncc)')` to `('$^4$He', '(ncc/g)')` in `MAIN_COLS` and `FULL_COLS`; regenerate. Use the weighed mass, as for eU.

Also update Results › Gympie (line 853–855), which quotes ⁴He in ncc/mg; once the table is per gram, give those values in the same unit.

### 8.8 U and Th in sulfides: remove the assertions (Ken #10 and related notes)

§5 and 3i already delete the passage Ken quotes (lines 1171–1178), the "essentially non-radiogenic" sentence (1177–1178, the only instance of "non-radiogenic"), and the conclusion "Neither pyrite nor arsenopyrite itself hosts appreciable U or Th…" (1380–1383). Ken's point that eU ~1 ppm is high means nothing in the chapter should imply the opposite. Four further places assert, rather than show, that inclusions carry the U and Th:

| Line | Current | Proposed |
|---|---|---|
| 397 (Trace Metal Analysis) | "required further processing to dissolve fine U-Th bearing rutile inclusions" | "required further processing to dissolve fine rutile inclusions" (also in 9.9) |
| 841 (Results › Gympie) | "later adopted to fully dissolve fine U-Th-Sm-bearing rutile inclusions" | "later adopted to dissolve fine rutile inclusions" |
| 1192–1196 (Origin of Radiogenic Helium) | "Because apatite preferentially incorporates U, Th, and especially Sm… can dominate a sulfide aliquot's bulk eU budget…" | Delete (3i) |
| 1198–1203 (same) | "analogously inclusion-hosted, U-Th budget… These rutile needles are the most likely U-Th-Sm-He source…" | "SEM imagery shows abundant fine, needle-like rutile and larger feldspar inclusions in the Gympie arsenopyrite (Fig.~…)." (3i, §6.9) |
| 1232 (Fig. 3.15 caption) | "the dominant host of the aliquots' U-Th-Sm budget" | Delete (8.6). *Applied 2026-12-04.* |

The Kidd Creek eU trend (lines 1259–1261) is stated as data, which is fine. If you want to keep any claim about where U and Th reside, it needs evidence Ken would accept, such as element maps or spot analyses of inclusions and host.

### 8.9 Implantation at the grain margin (Ken #11)

4a already replaces this interpretation (Results › Gympie, lines 855–859), and Ken's objection is a good reason: for crystals much larger than the ~20 µm alpha stopping distance, a marginal U-rich phase adds only a small share of the helium, so tripling an aliquot's helium that way is hard. No further change needed. **[Ben: optional, give the typical crystal size of the dated aliquots in Sample Preparation (line 341–342). Aliquot masses were 1.3–9.4 mg.]**

### 8.10 Excess helium (Ken's unnumbered note)

**Ben's decision:** pre-irradiation ³He/⁴He were measured for some samples (Kidd Creek and Franklin) and are already reported; not for Gympie. No action needed. Recorded here so the question is closed. If a reviewer raises it again, the draft paragraph from the 2026-12-03 version of this section (in the chat) can be reused.

### 8.11 Dial down the conclusion (Ken #14)

**Where.** Conclusions, closing paragraph, lines 1398–1406 ("Together, these results support pyrite and arsenopyrite U-Th/He dating as a viable complement…"). The §5 replacement is still too upbeat for Ken. Proposed:
```latex
These experiments show that pristine pyrite is highly retentive of helium, which makes it a
candidate U-Th/He chronometer. The natural samples show that realizing this is not
straightforward. Gympie ages scatter well beyond their analytical uncertainty, and Kidd Creek ages
require substantial helium loss by an unidentified mechanism. Several of these complications have
more than one possible explanation that the present data cannot distinguish. Constraining the
mechanisms of helium loss in deformed or recrystallized sulfides, and the reproducibility of sample
preparation, are prerequisites for interpreting sulfide U-Th/He ages with confidence.
```
Match the rest of the Conclusions to this register: "remarkably helium-retentive" (line 1347) is fine for pristine pyrite; drop "remarkable" from the Discussion subsection title at line 905 ("Remarkable Helium Retentivity of Pyrite and Arsenopyrite" → "Helium Retentivity of Pyrite and Arsenopyrite") and "extraordinarily" from line 908.

---

## 9. Concision (added 2026-12-04, at Ben's request)

The body is about 12,300 words (lines 13–1407, excluding comments). The rewrites below would cut roughly 2,100 words (~17%) without removing any result. With §4c (the Gympie discussion, ~800 words → ~230) and the captions in 8.6, the total reduction is closer to a quarter. Each item gives the location, the approximate word count before → after, and replacement text. Numbers and citations are preserved except where a dropped citation is named explicitly. Work through these after §§2–5 and 8, since several overlap.

General patterns to watch while editing, beyond these passages:
- **Roadmap sentences** ("…are discussed here," "…are discussed before…," "The methodology… is discussed in…"). Cut them; the headings do this work.
- **Evaluative adverbs:** "Unfortunately" (lines 653, 1130), "Contrastingly" (998), "Admittedly" (919), "Unsurprisingly" (249), "clearly", "decisively" (828). Most can go without loss.
- **Restating a figure's content in both caption and text.** 8.6 moves it to the text only.
- **Methods already described in Chapter 1.** Refer to them instead of repeating (9.7, 9.8).

### 9.1 Introduction, opening paragraph (lines 15–26; 119 → ~60 words)
```latex
Sulfide minerals host many of the crust's base and precious metals, and the timing of their
formation is central to understanding ore-forming processes. Yet the age of sulfide mineralization
remains poorly resolved in many deposits, from epithermal systems to magmatic sulfide deposits in
mafic intrusions, because ore-forming systems are often multistage and overprinted and because few
methods date sulfides directly.
```

### 9.2 Introduction › An Alternative and Complement to Re-Os Dates (lines 31–66; 301 → ~160 words)
Merge the three paragraphs:
```latex
Re-Os is the most widely applied method for dating sulfides directly, exploiting the Re that pyrite,
molybdenite, arsenopyrite and pyrrhotite can accommodate
\citep{chen2015,hnatyshin2026,schoenberg1999,ostendorf2019,selby2002}. However, many published
Re-Os ages show scatter or internal inconsistencies \citep{stein2003,suzuki2001,li2025,lyu2020},
n-TIMS analysis is available in few laboratories \citep{ackerman2025}, and sulfides other than
molybdenite require gram quantities \citep{qi2010}, which limits the method's ability to resolve
distinct episodes in multistage systems.

Independent chronometers applied together can separate hydrothermal alteration from cooling,
exhumation and earlier host-rock emplacement. \citet{selby2002}, for example, showed that Re-Os
molybdenite ages record mineralization in the Tintina Gold Belt, Alaska, more faithfully than
thermally sensitive Ar-Ar mica ages. Molybdenite is uncommon, whereas pyrite is nearly ubiquitous in
sulfide ores. A pyrite U-Th/He chronometer, and similar chronometers for arsenopyrite, galena and
sphalerite, would extend this approach to many more deposits.
```

### 9.3 Introduction, motivating examples (lines 68–94; 244 → ~110 words)
Keep the Bushveld example (it ties to the dissertation conclusion); reduce Norilsk and Sonju Lake to one sentence:
```latex
The Bushveld Complex, the largest known platinum-group element deposit, illustrates the
opportunity. In its sulfide-bearing upper critical zone, zircon U-Pb ages span
$\approx$2057--2060~Ma while rutile ages are younger, $\approx$2053~Ma \citep{scoates2021}, and Re-Os
systematics indicate several sulfide mineralization events within one horizon that Re-Os and Rb-Sr
isochrons cannot resolve from the emplacement age \citep{schoenberg1999}. Because U-Th/He yields an
age for every aliquot rather than an isochron, it could in principle resolve such events. The
timing of sulfide saturation and later hydrothermal reworking is similarly unresolved at
Norilsk-Talnakh \citep{yao2021} and in the Sonju Lake Intrusion \citep{park2004}.
```

### 9.4 Introduction › The Single-Jump Migration Model (lines 204–253; 452 → ~190 words)
```latex
\citet{shukolyukov2009} and \citet{yakubovich2010} describe helium migration with a
``single-jump'' model, in which helium occupies discrete energy minima in the crystal and escapes
by thermally activated jumps, rather than with the volume diffusion model of most thermochronology
\citep{dodson1973,farley2000}. Within this framework, \citet{shukolyukov2012} developed the
\textsuperscript{190}Pt-\textsuperscript{4}He chronometer for native platinum, and
\citet{yakubovich2015} extended it to sperrylite (PtAs\textsubscript{2}), which is isostructural with
pyrite and proved highly helium retentive. \citet{yakubovich2019} heated a range of
silica-encapsulated sulfides without a sulfur buffer and found pyrite anomalously retentive, and
\citet{yakubovich2019,yakubovich2020} reported the first pyrite U-Th/He ages: 382 $\pm$ 12~Ma for
the Uzelga Cu-Zn VMS deposit, South Urals, older than regional prehnite-pumpellyite metamorphism.
Their rapid, monotonic heating schedules, however, record abrupt helium loss near the upper
stability limit of pyrite at $\sim$700\textdegree C \citep{toulminbarton1964}, and so say little
about helium loss in nature. Here we characterize helium migration in sulfides with sulfur-buffered
step heats of proton-irradiated samples.
```
**Drops citations:** `harrison1985`, `fortiergiletti1989`, `lovera1991`, `wolf1996`, `lee1997` (the volume-diffusion citation list) and `ratzke1992`, `costhickman1975`, `wilson1973` (the Western single-jump sentence on metals). Note that §1's 1d text cites `lovera1991`, so if you keep that sentence, the key remains in use. **[Ben: check you are happy to drop the rest.]**

### 9.5 Introduction › Geologic Setting › Kidd Creek (lines 269–299; 305 → ~140 words)
```latex
Kidd Creek is one of the world's largest VMS deposits, with past production and reserves exceeding
138.5~Mt \citep{hannington1999}. It lies in the Late Archean Kidd-Munro assemblage of the Abitibi
subprovince, where the orebodies formed mainly by subseafloor replacement of volcaniclastic rocks in
a rift-related graben \citep{hannington1999}. U-Pb zircon ages of the oldest footwall rhyolite
(2716.1 $\pm$ 0.6~Ma) and the youngest quartz porphyry (2711.5 $\pm$ 1.2~Ma) bracket mineralization
within a few million years \citep{hannington1999}. The region has since been a stable platform for
hundreds of millions of years, as recorded by apatite U-Th/He and fission-track ages
\citep{sturrock2024}, and the deposit hosts ancient groundwaters \citep{lollar2019}.
```
**Drops** grades, the 2717 Ma onset age, and the oxygen-isotope sentence with `king1997` (none is used later). Also drops "ideal natural laboratory." The Gympie setting is handled by 4d.

### 9.6 Methods: Helium Mass Spectrometry, irradiated samples and Rustenburg (lines 594–641; ~370 → ~150 words)
Includes Ken #1 (8.1), Ken #3 (8.2) and Ken #6 (8.5):
```latex
For the irradiated samples, evolved gas was purified on a charcoal trap at liquid-nitrogen
temperature, a titanium sponge getter and a SAES NP10 getter, then expanded into the
Helix-MC-Plus\textsuperscript{10K}. \textsuperscript{3}He was measured on a pulse-counting electron
multiplier and \textsuperscript{4}He on a Faraday detector in peak-hopping mode. We determined that
the instrument has adequate abundance sensitivity to completely separate \textsuperscript{3}He from
\textsuperscript{4}He. \textsuperscript{4}He signals were near blank for all irradiated samples and
are not interpreted. A \textsuperscript{3}He-rich standard analyzed every 8~h reproduced to within
1\% (2$\sigma$) over rolling sets of five, except during the final steps of 112123SalAspIrr, when the
ion source began to fail; those steps, $<$0.2\% of the sample's helium, are excluded.

After the step heats, the LVCOPy230630 and GalTS230630 ampoules were broken and degassed at
1100\textdegree C in a resistance furnace, and their \textsuperscript{3}He and \textsuperscript{4}He measured on a Helix SFT.
The total \textsuperscript{3}He of the other irradiated pyrites was estimated from the measured
concentration of LVCOPy230630, and the chalcopyrite was assumed fully degassed. The total
\textsuperscript{4}He content of the Rustenburg pyrite was not measured; we assume 200~nccSTP, a
conservatively low estimate based on other Rustenburg aliquots.

Radiogenic \textsuperscript{4}He released from the Rustenburg pyrite was measured by isotope
dilution with a \textsuperscript{3}He spike on a Pfeiffer Prisma QMS 200 quadrupole mass
spectrometer. After each step, the evolved gas was mixed with the spike, frozen onto charcoal at
14~K, and released to the mass spectrometer at 36~K.
```
**Drops** the mass-offset/HD⁺ peak-setting description and "Months of helium measurements… have shown this approach to be reliable" (lines 601–608).

### 9.7 Methods: Encapsulation (lines 547–581; 358 → ~130 words)
The cleaning and pulling of tubes is described in Chapter 1 (`TubeMethodPaper_body.tex`, line 39).
```latex
Ampoules were prepared as described in Chapter~\ref{ch:apparatus}. Weighed sulfide aliquots were
loaded into 3~mm inner diameter silica glass pipettes with fused sulfur, or with crystalline realgar
for arsenopyrite, then evacuated to $<$60~mtorr and flame-sealed. In one pyrite ampoule
(112123LVCOPyIrr), silica glass shards above and below the grains kept the pyrite out of the sulfur
liquid. Inner and outer diameters were measured with a calibrated stereo microscope to determine
the geometric factors in Table~\ref{tab:ch3-step-heat-tubes}; for LVCOPy230630, which was not
measured, we assigned 3000~cm\textsuperscript{-2} to estimate permeation-lag uncertainties. Ampoules
were mounted in copper packets on a K-type thermocouple in an ultra-high-vacuum lamp heating cell
\citep{farley1999} and held at 100\textdegree C under dynamic vacuum for at least 30 minutes before
each experiment.
```

### 9.8 Methods: Analytical Methods for Step Heat Experiments (lines 649–691; 488 → ~180 words)
The bounding method is derived in Chapter 1; here it only needs stating.
```latex
The ampoules were treated as effectively transparent to helium, so permeation steps
(Chapters~\ref{ch:apparatus} and~\ref{ch:goethite}) were rarely used. This was adequate for most
pyrite and arsenopyrite steps and many galena and chalcopyrite steps, but not for the sphalerite and
chalcocite experiments or for some low-temperature steps of the others, which are discussed only
qualitatively. For the remaining steps we bound the helium left in the ampoule with the method of
Chapter~\ref{ch:apparatus} (\S\ref{bounding-method}), which requires no permeation steps but assumes
the ampoule has reached steady state and the release rate from the mineral is constant or
decreasing. We apply it only to steps with $\lambda t \geq 4$, for which 1.8\% of the previous
step's excess remains (Eq.~\eqref{eq:s6-8}); $\lambda = KGRT$, where $K$ is the permeation
coefficient \citep{swets1961}, scaled to \textsuperscript{3}He with the ratio of \citet{jones1953},
$G$ the geometric factor, $R$ the gas constant, $T$ temperature and $t$ time. Steps with
$\lambda t < 4$ are not plotted but bound preceding steps (Eq.~\eqref{eq:steadystate}). The
resulting asymmetric uncertainties are propagated through the inversion of
\citet{fechtigkalbitzer1966} (Eq.~\eqref{eq:diffusivity-bounds}) and greatly exceed the analytical
uncertainties.
```

### 9.9 Methods: Helium Analysis and Trace Metal Analysis (lines 361–401; 708 → ~380 words)
This is also my best guess for Ken's "this section needs to be made more clear," so it is restructured as well as shortened. It includes 8.8 (no "U-Th bearing" for rutile).
```latex
Encapsulated samples were wrapped in Ni foil and loaded into an autosampler, with a procedural
blank (an empty ampoule) first, and held at 80--100\textdegree C under ultra-high vacuum for at least
12~h to remove atmospheric helium. Without this step, the atmospheric helium in each ampoule (tens of
nccSTP; Chapter~\ref{ch:apparatus}) produced large and inaccurate corrections
(Fig.~\ref{fig:ch3-durango-age-vs-ra}). The step reduced the atmospheric helium of the procedural
blanks by a factor of 5--10. We corrected for the remainder by subtracting \textsuperscript{4}He in
proportion to measured \textsuperscript{3}He at the atmospheric ratio (1.39 $\times$ 10\textsuperscript{-6}).
This correction is approximate, because permeation through silica glass fractionates
\textsuperscript{3}He/\textsuperscript{4}He \citep{shelby1971,jones1953} and each ampoule permeates
differently, but it is small for these samples, which contain hundreds of nccSTP of helium. Durango
aliquots $>$0.5~mg give a weighted mean age of 32.1 $\pm$ 0.2~Ma, matching the accepted age
\citep{farley2000}. Samples were then dropped individually into a resistance furnace and heated to
1000--1200\textdegree C for 15~minutes, far above the stability fields of pyrite and arsenopyrite,
and helium was measured on a Thermo Fisher Helix SFT after purification on charcoal at 77~K, an SAES-10
getter and a heated titanium getter, cryofocusing at 14~K and release at 34~K. Sensitivities were
calibrated against a \textsuperscript{3}He-enriched air standard.

After helium analysis, ampoules were matched to their pre-analysis photographs and masses; about
20\% were lost when ampoules broke in the autosampler or furnace. Residual Ni foil was removed, and
the ampoules were cleaned ultrasonically in ethanol and water, crushed under water with an agate
pestle in acid-washed Teflon beakers, and dried. Samples were spiked with \textsuperscript{235}U,
\textsuperscript{230}Th and V and digested in concentrated HNO\textsubscript{3} in closed beakers.
The glass, which contains $\approx$50~ppb U and 30~ppb Th, was left intact; nitric acid in prolonged
contact with it carried no detectable U or Th. Kidd Creek and Durango solutions were then diluted for
analysis. Gympie samples, to dissolve fine rutile inclusions, and Gogebic hematite were additionally
dried, taken up in concentrated HCl, and heated in Parr vessels at 200\textdegree C for 24~h, then
returned to HNO\textsubscript{3} and diluted.

U and Th were measured by isotope dilution on an Agilent 8800 ICP-MS, and other elements as ratios
to spike V, calibrated against a spiked standard solution analyzed throughout the run. Arsenic was
measured to distinguish pyrite from arsenopyrite and as a check against Fe and the weighed mass. The
procedural blank, processed identically, had U and Th below detection and other elements at 1--5\%
of sample values, and was subtracted.
```
Then the Gogebic paragraph from 8.3. **Drops** the unheated furnace-blank sentence (382–383), the "Future work may develop…" sentence (366–367) and the pestle-rinsing and pipetting details.

### 9.10 Discussion › Remarkable Helium Retentivity…, Fourier-number paragraph (lines 907–922; 261 → ~120 words)
```latex
Pyrite and, to a lesser extent, arsenopyrite released little helium: cumulative fractional yields
never exceeded 5\% in any experiment, even after repeated heating at 500--600\textdegree C. To
compare these yields with other minerals heated on different schedules, we convert each step's
time and temperature to a Fourier number, $Fo = (D/a^2)_\mathrm{ref}\,t$, for a 1~$\mu$m
single-crystal hematite domain \citep{farley2018} (Fig.~\ref{fig:ch3-fo-comparison}). Because phases
differ in activation energy, the absolute dose is approximate, but the ranking of phases is the same
for reference activation energies of 149--171~kJ/mol. Cumulative fractional yield is dimensionless,
so \textsuperscript{3}He and \textsuperscript{4}He experiments can be plotted together.
```
Retitle as in 8.11.

### 9.11 Discussion › Inferring Bulk Helium Migration Behavior from Low Fractional Yields (lines 980–1022; 387 → ~130 words)
```latex
The most retentive sulfides released only a small fraction of their helium ($<$5\% for arsenopyrite
and the Rustenburg pyrite; $<$2\% for the Leadville pyrite), as in step heats of other highly
retentive phases such as baddeleyite \citep{baughmanflowers2018}, and no bulk loss mechanism other
than decomposition can be identified from these data. Early helium release from natural crystals
often reflects features peripheral to bulk diffusion, such as surface roughness, fine fractures or
radiation damage; in zircon and titanite, departures from linear Arrhenius behavior persist until
about 2--5\% of the helium is released \citep{reinersfarley1999,guenthner2013}, whereas
proton-irradiated synthetic monazite converges almost immediately \citep{farley2007}. Our
experiments therefore characterize the least retentive domains of these sulfides. Longer, hotter
steps would be needed to characterize their bulk behavior.
```
**Drops** `shusterfarley2009`, `flowers2009`, `flowers2007`, `shuster2006` (radiation-damage background). Note the 2% vs 3% inconsistency (§6.12) before finalizing.

### 9.12 Discussion › Comparison of Helium Step Heat Experiments of Natural Pyrites (lines 1026–1064; ~340 → ~200 words)
- **Delete lines 1026–1032** (roadmap paragraph, 64 words).
- **Lines 1053–1064** (107 → ~50 words):
```latex
Pyrite develops fractures and dislocations during deformation
\citep{gill1969,mcclayellis1983,barrie2011}. The Rustenburg pyrite contains abundant micron-scale
fractures (Fig.~\ref{fig:ch3-rustenburg-control-fractures}) and crushed easily, whereas the
Leadville pyrite was mechanically robust and homogeneous under SEM.
```
**Drops** `nash1979` and the dolomite-vein sentence (move "dolomite veins were avoided" to Methods if you want it).

### 9.13 Discussion › Leadville, CO Pyrite: Effects of Grain Size and Sulfur Liquid (lines 1085–1101; 186 → ~90 words)
The experimental design is already in Results (lines 711–714) and Methods.
```latex
Grain size differed by a factor of two between LVCOPy230630 (200~$\mu$m half-prism width) and
BigLVCOPy230707 (400~$\mu$m), and in 112123LVCOPyIrr glass shards kept the grains out of the sulfur
liquid. All three experiments overlap on the Arrhenius plot and record declining delta values
consistent with MDD behavior (Figs.~\ref{fig:ch3-sulfide-arrhenius-compilation}
and~\ref{fig:ch3-pyrite-delta-compilation}). The two smaller-grained aliquots have nearly identical
delta plots, so contact with sulfur liquid had no resolvable effect.
```

### 9.14 Discussion › Arsenopyrite, first paragraph (lines 1125–1138; 128 → ~70 words)
```latex
Arsenopyrite (FeAsS) has a distorted marcasite structure whose distortion, and therefore presumably
its helium diffusivity, varies with arsenic content \citep{morimotoclark1961}. Its equilibrium
arsenic content in turn increases with formation temperature \citep{barton1969,morimotoclark1961},
so retentivity may differ between samples, and the composition of our sample may have changed during
the experiment. One experiment cannot characterize arsenopyrite as a species.
```

### 9.15 Delete Discussion › Thermal Helium Migration Systematics for Other Sulfides (lines 1161–1167; 50 words)
It repeats Results lines 817–818, which already point to the SI.

### 9.16 Discussion › Effectiveness of the Ampoule Method (lines 883–884)
Delete the first sentence ("The methodology for the heating treatments and SEM imagery… is discussed in…"); the figure caption (8.6) points to the SI methods.

### 9.17 Conclusions, opening paragraph (lines 1336–1345; 103 → ~50 words)
Also fixes §6.1 (order of the two parts):
```latex
Sulfide geochronology relies almost entirely on Re-Os, which suits few phases and few laboratories
(\S\ref{sec:ch3-introduction}). This chapter characterized helium migration in sulfides with
sulfur-buffered step heats, then tested U-Th/He dating of pyrite and arsenopyrite at Kidd Creek and
Gympie.
```
