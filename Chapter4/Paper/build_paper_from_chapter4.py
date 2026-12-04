#!/usr/bin/env python3
"""
build_paper_from_chapter4.py -- port of thesis Chapter 4 (nGibbs) into a
G-Cubed (AGU, agujournal2019) manuscript plus Supporting Information.

Rules (from BJT, 2026-11-23):
  * cuts and moves ONLY -- no wording is changed and no prose is added.
    Prose blocks are copied verbatim from the thesis files; the only
    differences are markup required by AGU or by splitting the text across
    two documents, and every kind of such change is logged in
    Chapter4/Paper/PORT_CHANGELOG.md:
      - natbib citations -> apacite (\\citep -> \\cite, \\citet -> \\citeA,
        \\citealp -> \\citeNP, \\citep[e.g.,][]{} -> \\cite<e.g.,>{})
      - \\input{} files inlined (AGU forbids \\input in the submitted file)
      - landscape figures/tables -> sidewaysfigure/sidewaystable (AGU's preference)
      - heading levels promoted when a block moves into the SI
      - full-line LaTeX comments dropped
  * Template-required items with no source text (Key Points, Plain Language
    Summary, Acknowledgments, keywords) are left as clearly marked
    placeholders, NOT drafted.
  * Minor material goes to the SI; cross-references between the paper and
    the SI resolve with the xr package (compile each file twice).

Inputs (read only, never written):
  Chapter4/Writing/Chapter4_main_body_text.tex, chapter4_abstract.tex,
  Chapter4/Tables/*.tex, Chapter4/Figures/generated/*_macros.tex,
  Chapter4/Figures/nGibbsPhaseDiagram.py, nGibbsEarthMantle.py (+ prints.txt),
  references.bib
Outputs (new files):
  Chapter4/Writing/nGibbsPaper.tex, nGibbsPaper_SI.tex, nGibbsPaper.bib,
  agujournal2019.cls, agutexSI2019.cls (copied from the AGU template if present
  next to this script), and Chapter4/Paper/PORT_CHANGELOG.md.

The line numbers below refer to the thesis body as of 2026-11-24 05:36 UTC.
Each block asserts the first characters of its first line, so if the thesis
text has moved, the script stops instead of silently copying the wrong lines.
Re-running refuses to overwrite the paper files unless --force is given.
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.normpath(os.path.join(HERE, '..'))          # Chapter4/
ROOT = os.path.normpath(os.path.join(CH, '..'))          # DissertationBJT/
W = os.path.join(CH, 'Writing')
T = os.path.join(CH, 'Tables')
G = os.path.join(CH, 'Figures', 'generated')
FIG = os.path.join(CH, 'Figures')

OUT_MAIN = os.path.join(W, 'nGibbsPaper.tex')
OUT_SI = os.path.join(W, 'nGibbsPaper_SI.tex')
OUT_BIB = os.path.join(W, 'nGibbsPaper.bib')
OUT_LOG = os.path.join(HERE, 'PORT_CHANGELOG.md')

if not ('--force' in sys.argv) and any(os.path.exists(p) for p in (OUT_MAIN, OUT_SI)):
    sys.exit('Paper files already exist; edit them directly or re-run with --force.')


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


body = read(os.path.join(W, 'Chapter4_main_body_text.tex')).split('\n')
LOG = []          # (destination, description)
MOVES = []        # (lines, destination, note)


def strip_comments(lines):
    return [l for l in lines if not l.lstrip().startswith('%')]


def blk(a, b, expect, dest, note=''):
    """Thesis body lines a..b (1-indexed, inclusive), comments removed."""
    assert body[a - 1].lstrip().startswith(expect), (a, body[a - 1][:90], expect)
    MOVES.append((a, b, dest, note))
    return '\n'.join(strip_comments(body[a - 1:b])).strip('\n')


def cut(a, b, expect, note):
    assert body[a - 1].lstrip().startswith(expect), (a, body[a - 1][:90], expect)
    MOVES.append((a, b, 'CUT', note))
    return ''


def tex_file(path, drop_input=True):
    """A small generated .tex file, comments removed (for inlining)."""
    lines = strip_comments(read(path).split('\n'))
    return inline_inputs('\n'.join(lines).strip('\n'))


# ---------------------------------------------------------------- markup only
def to_apacite(s):
    s = s.replace(r'\citep[e.g.,][]{', r'\cite<e.g.,>{')
    s = re.sub(r'\\citep\{', r'\\cite{', s)
    s = re.sub(r'\\citet\{', r'\\citeA{', s)
    s = re.sub(r'\\citealp\{', r'\\citeNP{', s)
    assert '\\citep' not in s and '\\citet' not in s and '\\citealp' not in s, 'unconverted citation'
    return s


def landscape_fig_to_sideways(s):
    """\\begin{landscape}\\begin{figure}[p] ... \\end{figure}\\end{landscape}
    -> \\begin{sidewaysfigure} ... \\end{sidewaysfigure} (same for tables)."""
    s = re.sub(r'\\begin\{landscape\}\s*\\begin\{figure\}\[p\]', r'\\begin{sidewaysfigure}', s)
    s = re.sub(r'\\end\{figure\}\s*\\end\{landscape\}', r'\\end{sidewaysfigure}', s)
    s = re.sub(r'\\begin\{landscape\}\s*\\begin\{table\}\[p\]', r'\\begin{sidewaystable}', s)
    s = re.sub(r'\\end\{table\}\s*\\end\{landscape\}', r'\\end{sidewaystable}', s)
    # two consecutive [p] figures inside one landscape block
    s = re.sub(r'\\end\{figure\}\s*\\begin\{figure\}\[p\]',
               r'\\end{sidewaysfigure}\n\n\\begin{sidewaysfigure}', s)
    assert 'landscape' not in s, 'unconverted landscape block'
    return s


def promote(s, n=1):
    """Raise heading levels by n (for blocks that become top-level SI text)."""
    for _ in range(n):
        s = s.replace(r'\section{', r'\SECTION{')
        s = s.replace(r'\subsection{', r'\section{')
        s = s.replace(r'\subsubsection{', r'\subsection{')
        s = s.replace(r'\paragraph{', r'\subsubsection{')
        s = s.replace(r'\SECTION{', r'\section{')
    return s


def cached_figure(s):
    """Thesis \\IfFileExists{...}{\\includegraphics...}{\\fbox{Missing...}} -> \\includegraphics."""
    return re.sub(r'\\IfFileExists\{[^}]*\}%\s*\{(\\includegraphics[^\n]*\})\}%\s*\{\\fbox\{[^\n]*\}\}',
                  r'\1', s)


def inline_inputs(s):
    """Replace \\input{Chapter4/...} with the file's content (AGU: no \\input)."""
    def rep(m):
        rel = m.group(1)
        p = os.path.join(ROOT, rel if rel.endswith('.tex') else rel + '.tex')
        return tex_file(p)
    return re.sub(r'\\input\{(Chapter4/[^}]*)\}', rep, s)


def listing_inline(s):
    """\\lstinputlisting[...]{Chapter4/Figures/x.py} and \\cachedoutput{...} -> inline
    lstlisting environments (AGU: no external text files)."""
    def rep_lst(m):
        opts, rel = m.group(1), m.group(2)
        code = read(os.path.join(ROOT, rel)).rstrip('\n')
        return '\\begin{lstlisting}[' + opts + ']\n' + code + '\n\\end{lstlisting}'
    s = re.sub(r'\\lstinputlisting\[(.*?)\]\{(Chapter4/Figures/[^}]*\.py)\}', rep_lst, s, flags=re.S)

    def rep_out(m):
        out = read(os.path.join(ROOT, m.group(1))).rstrip('\n')
        return '\\begin{lstlisting}[style=thesisoutput]\n' + out + '\n\\end{lstlisting}'
    s = re.sub(r'\\cachedoutput\{([^}]*)\}', rep_out, s)
    return s


def finish(s):
    s = inline_inputs(s)
    s = listing_inline(s)
    s = to_apacite(s)
    s = landscape_fig_to_sideways(s)
    s = cached_figure(s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s


# ======================================================================
#  MAIN TEXT
# ======================================================================
M = []
m = M.append

# 1 Introduction --------------------------------------------------------
m(blk(3, 30, r'\section{Introduction}', 'main', 'Introduction; Motivation (first two paragraphs)'))
m(blk(33, 77, r'\paragraph{Compositional inversion', 'main', 'Motivating problems (5 \\paragraph blocks)'))
m(blk(79, 127, r'\subsection{Previous Work}', 'main', 'Previous Work; Properties and Innovations'))

# 2 Methods -----------------------------------------------------------------
m(blk(129, 161, r'\section{Methods}', 'main', 'Network architecture: the discontinuity problem'))
m(blk(164, 232, r'\subsubsection{Variables}', 'main', 'Variables (Table key); Inputs (units; entropy as input)'))
m(blk(245, 256, r'\subsubsection{Compositional basis}', 'main', 'Compositional basis (component tables -> SI)'))
m(blk(271, 277, r'\emph{nGibbs} accepts one of two inputs', 'main', 'Redox inputs'))
m(blk(279, 314, r'\subsubsection{Forward pass}', 'main', 'Forward pass + schematic (softmax justification -> SI)'))
m(blk(709, 841, r'\subsection{Conservation of mass}', 'main', 'Conservation of mass: problem + Lagrange solution'))
m(blk(918, 950, r'\subsubsection{The iterative correction}', 'main', 'Iterative correction; bulk parity figure (seeding -> SI)'))
m(blk(952, 977, r'\subsection{Data generation}', 'main', 'Bulk composition sampling (fO2 paragraph -> SI)'))
m(blk(988, 1007, r'Manganese and nickel', 'main', 'Mn/Ni exclusion; state-variable sampling'))
m(blk(1159, 1174, r'\subsubsection{Partitioning}', 'main', 'Partitioning (Data preparation filters -> SI)'))
m(blk(1179, 1240, r'\subsection{Training}', 'main', 'Objective; chemistry, bulk, abundance losses; smoothed abundance'))
m(blk(1254, 1395, r'The softplus function is continuous', 'main', 'Affinity-naive and affinity-aware losses (2 figs -> SI)'))
m(blk(1407, 1431, r'\paragraph{The affinity-aware objective.}', 'main', 'Affinity-aware objective (table + loss map -> SI)'))
m(blk(1468, 1473, r'The \textsc{HeFESTo} emulators within', 'main', 'Which objective each emulator family uses'))
m(blk(1532, 1558, r'\subsubsection{Temperature model', 'main', 'Temperature model description (evaluation -> SI)'))
m(blk(1579, 1602, r'\subsection{Material Properties', 'main', 'Material properties (listing -> SI)'))
m(blk(1621, 1635, r'\textsc{MELTS} and \textsc{HeFESTo} evaluate', 'main', 'EOS validation; benchmarking machines (protocol -> SI)'))

# 3 Results -----------------------------------------------------------------
m(blk(1660, 1724, r'\section{Results}', 'main', 'Results intro + quality tables; presence; mass; Earth phase sections'))
m(blk(1734, 1800, r'Figure~\ref{fig:ch4-sections-phase-melts102} shows', 'main',
      'MELTS phase sections; liquid lines of descent; material properties text'))
m(blk(1802, 1814, r'\begin{landscape}', 'main', 'HeFESTo Earth property sections figure'))
m(blk(1826, 1833, r'Figure~\ref{fig:ch4-eos-terms} separates', 'main', 'EOS-term error decomposition (figure -> SI)'))
m(blk(1855, 1858, r'For \textsc{MELTS} 1.0.2 (Fig.', 'main', 'MELTS property text (figure -> SI)'))
m(blk(1885, 1922, r'\input{Chapter4/Tables/tab_eos_terms_timing_macros}', 'main',
      'Timing table; computational performance + figure'))

# 4 Application -------------------------------------------------------------
m(blk(1954, 1954, r'\section{Application}', 'main', 'Application heading (Availability -> SI)'))
m(blk(1970, 1999, r'\subsection{\textsc{PetThermoTools} Integration}', 'main', 'PetThermoTools integration; phase diagrams text'))
m(blk(2009, 2050, r'\begin{figure}[H]', 'main', 'Phase diagram figure; seismic inversions text'))
m(blk(2068, 2079, r'\begin{figure}[H]', 'main', 'Whole-mantle profiles figure'))
m(blk(2107, 2115, r'\subsection{Mantle thermochemistry', 'main', 'pHMELTS emulator (first paragraph only)'))
cut(2117, 2134, r'Existing methods for recovering primary', 'PRIMELT2/PRIMARSMELT and multiple-saturation review of a planned (not yet built) model')

# 5 Discussion, 6 Conclusions -------------------------------------------------
m(blk(2136, 2229, r'\section{Discussion}', 'main', 'Discussion; Conclusions'))

# Open Research (AGU-required heading replaces "Code and Data Availability")
open_research = blk(2234, 2238, r'The \emph{nGibbs} source code', 'main',
                    'Code and Data Availability text -> Open Research section')

# cut bookkeeping for lines that are only comments / blank between blocks
cut(1155, 1157, '%', 'commented-out table placeholder (no text)')
cut(2083, 2083, r'\clearpage', 'page break before the split-caption figure (layout only)')
cut(2232, 2232, r'\section*{Code and Data Availability}', 'heading replaced by AGU "Open Research"')

main_body = finish('\n\n'.join(M))
open_research = finish(open_research)

# ======================================================================
#  SUPPORTING INFORMATION
# ======================================================================
S = []
s = S.append

s(r'\section{Inputs}' + '\n' + blk(234, 242, r'The full non-compositional feature vector', 'SI',
  'Input normalization and renormalization (under original heading "Inputs")'))
s(r'\section{Compositional basis}' + '\n' + blk(258, 269, r'% Component tables', 'SI',
  'MELTS/HeFESTo component tables; graphite and native-iron oxide representations'))
s(promote(blk(316, 358, r'\subsubsection{Thermodynamic justification for softmax', 'SI',
  'Thermodynamic justification of the softmax chemistry heads'), 2))
s(promote(blk(360, 532, r'\subsection{A non-negative, closure-preserving', 'SI',
  'Pyroxene and spinel reparameterization (all of it)')))
s(promote(blk(535, 706, r'\subsection{Legality constraint', 'SI', 'Pyroxene/spinel legality correction (all of it)')))
s(r'\section{Conservation of mass}' + '\n' + promote(blk(843, 853, r'\paragraph{Why the Lagrange form is used.}', 'SI',
  'Why Lagrange rather than SVD (GPU timing)'), 2) + '\n\n' + promote(blk(855, 884, r'\subsubsection{Regularization}', 'SI',
  'Regularization + D^T D histogram'), 1) + '\n\n' + promote(blk(886, 916, r'\subsubsection{Seeding phases', 'SI',
  'Seeding phases for unexplained elements'), 1))
s(r'\section{Data generation}' + '\n' + r'\subsection{Bulk composition sampling}' + '\n'
  + blk(979, 986, r'In order to train emulators that perform well in a variety of redox', 'SI',
        'fO2 assignment and Fe3+/Fe2+ parameterization (under original heading)')
  + '\n\n' + promote(blk(1009, 1118, r'\subsubsection{Execution}', 'SI',
        'Execution (codes, versions, machines, suppressed phases, resampling, attrition); Coverage figures'), 1))
s(promote(blk(1120, 1152, r'\subsection{Data preparation}', 'SI', 'Data preparation: filters, rare-phase removal, shuffling')))
s(r'\section{Training}' + '\n'
  + blk(1242, 1252, r'\begin{figure}[htbp]', 'SI', 'Softplus figure') + '\n\n'
  + blk(1397, 1405, r'\begin{figure}[htbp]', 'SI', 'Affinity activation figure') + '\n\n'
  + blk(1432, 1466, r'\begin{table}[!htb]', 'SI', 'Affinity-aware loss hyperparameter table; loss-map sentence + figure') + '\n\n'
  + promote(blk(1477, 1530, r'\subsubsection{Training schedule}', 'SI', 'Training schedule, optimizer, adaptive dropout, history figure'), 1))
s(r'\section{Temperature model for isentropic emulators}' + '\n' + blk(1560, 1577,
  r'\input{Chapter4/Figures/generated/temperature_model_parity_metrics}', 'SI', 'Temperature-model evaluation + parity figure'))
s(r'\section{Material Properties from Phase Equilibria}' + '\n' + blk(1604, 1619, r'\begin{lstlisting}', 'SI',
  'HeFESTo property pseudocode listing'))
s(r'\section{Performance benchmarking}' + '\n' + blk(1637, 1658, r'\textsc{MELTS} 1.0.2 was timed', 'SI',
  'Benchmark protocol details') + '\n\n' + blk(1924, 1945, r'For the \textsc{MELTS} property calculation benchmark', 'SI',
  'MELTS property-route benchmark paragraph + figure'))
s(r'\section{Results}' + '\n'
  + blk(1726, 1732, r'\begin{figure}[htbp]', 'SI', 'HeFESTo Mars phase sections figure') + '\n\n'
  + blk(1816, 1824, r'\begin{landscape}', 'SI', 'HeFESTo Mars property sections figure') + '\n\n'
  + blk(1837, 1853, r'\begin{landscape}', 'SI', 'EOS-terms figure') + '\n\n'
  + blk(1860, 1870, r'\begin{landscape}', 'SI', 'MELTS 1.0.2 property sections figure'))
s(r'\section{Application}' + '\n' + promote(blk(1956, 1968, r'\subsection{Availability and installation}', 'SI',
  'Availability and installation (pip)'), 0)
  + '\n\n' + r'\subsection{Phase diagrams}' + '\n' + blk(2001, 2007, r'% Example using PTT', 'SI',
  'Phase-diagram listing + output (under original heading)')
  + '\n\n' + r'\subsection{Seismic inversions of the thermochemical structure of planetary mantles}' + '\n'
  + blk(2059, 2066, r'\lstinputlisting', 'SI', 'Earth-mantle listing + output (under original heading)')
  + '\n\n' + blk(2084, 2105, r'\begin{figure}[H]', 'SI', 'Phase abundances along the Earth profiles (image + split caption)'))

si_body = '\n\n'.join(S)
# the thesis splits fig2's image and caption across two floats (page-layout hack);
# in the SI they are one float again.
si_body = re.sub(r'\s*\\par\\smallskip\{\\footnotesize\\itshape Figure~\\ref\{fig:ch4-earth-mantle-phases\}; caption on the following page\.\}\s*\\end\{figure\}\s*\\begin\{figure\}\[H\]',
                 '\n', si_body)
si_body = si_body.replace(r'\clearpage' + '\n', '')
si_body = finish(si_body)
# SI-local heading suffixes from the moved blocks
si_body = si_body.replace(r'\section{A non-negative, closure-preserving reparameterization of the' + '\npyroxene',
                          r'\section{A non-negative, closure-preserving reparameterization of the pyroxene')

# ======================================================================
#  ABSTRACT, MACROS, BIB
# ======================================================================
abstract = '\n'.join(strip_comments(read(os.path.join(W, 'chapter4_abstract.tex')).split('\n'))).strip()
abstract = finish(abstract)

macros = '\n'.join([
    tex_file(os.path.join(T, 'results_macros.tex')),
    tex_file(os.path.join(T, 'train_sizes.tex')),
    tex_file(os.path.join(G, 'sections_HeFESToEarth_entropy_macros.tex')),
    tex_file(os.path.join(G, 'eos_terms_DMM_macros.tex')),
    tex_file(os.path.join(T, 'tab_eos_terms_timing_macros.tex')),
    tex_file(os.path.join(G, 'temperature_model_parity_metrics.tex')),
])
# the macro files are now in the preamble; drop the inlined copies from the bodies
for f in ('results_macros', 'train_sizes', 'sections_HeFESToEarth_entropy_macros', 'eos_terms_DMM_macros',
          'tab_eos_terms_timing_macros', 'temperature_model_parity_metrics'):
    txt = tex_file(os.path.join(T if os.path.exists(os.path.join(T, f + '.tex')) else G, f + '.tex'))
    main_body = main_body.replace(txt, '')
    si_body = si_body.replace(txt, '')
macros = macros.replace(r'\newcommand', r'\providecommand')

PREAMBLE_COMMON = r'''\usepackage{xcolor}
\usepackage{etoolbox}
\AtBeginDocument{\robustify\cite\robustify\citeA\robustify\citeNP}  % \cite inside SI captions
\usepackage{amsmath,amssymb,bm}
\usepackage{siunitx}
\usepackage{booktabs,array,multirow}
\usepackage{colortbl}
\usepackage{enumitem}
\usepackage{float}
\usepackage[final]{listings}  % the AGU classes pass [draft], which would blank listings
\usepackage{xr}
% hyperref clashes with the AGU class's apacite; links print as their text.
\providecommand{\href}[2]{#2}
\definecolor{NavyBlue}{RGB}{0,110,184}
\definecolor{OliveGreen}{RGB}{60,128,49}
\definecolor{BrickRed}{RGB}{182,50,28}
\lstdefinestyle{thesispython}{
  language=Python, basicstyle=\ttfamily\footnotesize,
  keywordstyle=\color{NavyBlue}\bfseries, commentstyle=\color{OliveGreen}\itshape,
  stringstyle=\color{BrickRed}, numbers=left, numberstyle=\tiny\color{gray}, numbersep=6pt,
  frame=single, rulecolor=\color{gray!60}, breaklines=true, columns=fullflexible,
  keepspaces=true, showstringspaces=false, upquote=true}
\lstdefinestyle{thesisoutput}{
  basicstyle=\ttfamily\footnotesize, frame=leftline, framerule=1.5pt,
  rulecolor=\color{gray!60}, backgroundcolor=\color{gray!8}, xleftmargin=1em,
  breaklines=true, columns=fullflexible, keepspaces=true}
\graphicspath{{../Figures/generated/}{../Figures/source/}{../Figures/}}
% Thesis macros used by the shared text.
\newcommand{\degC}{\ensuremath{^\circ\mathrm{C}}}
\providecommand{\code}[1]{\texttt{\detokenize{#1}}}
\providecommand{\sssref}[1]{\ref{#1}}   % plain-\ref fallback, as in the other paper builds
\newcommand{\todo}[1]{\textcolor{red}{\textbf{[TODO: #1]}}}
\newcommand{\PLACEHOLDER}[1]{\textcolor{red}{[#1]}}
% Numbers generated by the Chapter 4 figure/table scripts.
''' + macros + '\n'

main_tex = r'''%% nGibbs -- G-Cubed manuscript. GENERATED by Chapter4/Paper/build_paper_from_chapter4.py
%% from the thesis Chapter 4 text by cuts and moves only (see Chapter4/Paper/PORT_CHANGELOG.md).
%% Compile: pdflatex nGibbsPaper_SI; pdflatex nGibbsPaper; bibtex nGibbsPaper; pdflatex x2 (both files),
%% so that the xr cross-references between the paper and the SI resolve.
\documentclass[draft]{agujournal2019}
\usepackage{url}
\usepackage{lineno}
\linenumbers
\draftfalse
''' + PREAMBLE_COMMON + r'''\externaldocument{nGibbsPaper_SI}

\journalname{Geochemistry, Geophysics, Geosystems}

\begin{document}

\title{nGibbs: Fast Phase Equilibria and Material Property Calculations for Multicomponent Silicate Systems via Deep Learning}

\authors{Ben J. Thyer\affil{1}, Paul D. Asimow\affil{1}}
\affiliation{1}{Division of Geological and Planetary Sciences, California Institute of Technology, Pasadena, CA, USA}
\correspondingauthor{Ben J. Thyer}{bthyer@caltech.edu}

% KEY POINTS -- required (1-3, each <= 140 characters, complete sentences, no abbreviations). NOT DRAFTED.
\begin{keypoints}
\item \PLACEHOLDER{Key point 1 -- to be written}
\item \PLACEHOLDER{Key point 2 -- to be written}
\item \PLACEHOLDER{Key point 3 -- to be written}
\end{keypoints}

\begin{abstract}
''' + abstract + r'''
\end{abstract}

% PLAIN LANGUAGE SUMMARY -- required by G-Cubed (<= 200 words, no jargon). NOT DRAFTED.
\section*{Plain Language Summary}
\PLACEHOLDER{Plain Language Summary -- to be written}

''' + main_body + r'''

% ACKNOWLEDGMENTS -- funding (with grant numbers), thanks, and the AGU-required
% disclosure of AI-tool use (which AGU wants in Methods). NOT DRAFTED.
\acknowledgments
\PLACEHOLDER{Acknowledgments, funding, conflict-of-interest statement -- to be written}

\section*{Open Research}
''' + open_research + r'''

\bibliography{nGibbsPaper}

\end{document}
'''

si_tex = r'''%% nGibbs -- G-Cubed Supporting Information. GENERATED by Chapter4/Paper/build_paper_from_chapter4.py
\documentclass[draft,gc]{agutexSI2019}
\usepackage{rotating}
\makeatletter\providecommand{\ext@figure}{lof}\providecommand{\ext@table}{lot}\makeatother
\usepackage{subcaption}
''' + PREAMBLE_COMMON + r'''\externaldocument{nGibbsPaper}
\setkeys{Gin}{draft=false}
\renewcommand{\thesection}{S\arabic{section}}
\makeatletter  % agutexSI2019 labels sections with the bare counter; make \ref give S<n>
\patchcmd{\xxsection}{\the\c@section\fi}{\thesection\fi}{}{\PackageWarning{nGibbsSI}{section label patch failed}}
\makeatother
\renewcommand{\theequation}{S\arabic{equation}}
\renewcommand{\thefigure}{S\arabic{figure}}
\renewcommand{\thetable}{S\arabic{table}}
\AtBeginDocument{\renewcommand{\thelstlisting}{S\arabic{lstlisting}}}

\begin{document}
\title{Supporting Information for ``nGibbs: Fast Phase Equilibria and Material Property Calculations for Multicomponent Silicate Systems via Deep Learning''}
\authors{Ben J. Thyer\affil{1}, Paul D. Asimow\affil{1}}
\affiliation{1}{Division of Geological and Planetary Sciences, California Institute of Technology, Pasadena, CA, USA}

\begin{article}

\noindent\textbf{Contents of this file}
\begin{enumerate}
\item Text S1 to S''' + str(len(S)) + r'''
\item Figures S1 to \ref{fig:ch4-earth-mantle-phases}
\item Tables S1 to \ref{tab:affloss}
\item Listings S1 to \ref{lst:ch4-earth-mantle}
\end{enumerate}

\noindent\textbf{Introduction}
\PLACEHOLDER{SI introduction -- to be written}

''' + si_body + r'''

\end{article}

\bibliography{nGibbsPaper}
\end{document}
'''

# ---------------------------------------------------------------- bibliography
def cited_keys(*texts):
    keys = set()
    for t in texts:
        for m_ in re.finditer(r'\\cite(?:A|NP)?(?:<[^>]*>)?(?:\[[^\]]*\])?\{([^}]*)\}', t):
            keys.update(k.strip() for k in m_.group(1).split(','))
    return keys


keys = cited_keys(main_tex, si_tex)
bibsrc = read(os.path.join(ROOT, 'references.bib'))
entries = {}
for m_ in re.finditer(r'@(\w+)\s*\{\s*([^,\s]+)\s*,', bibsrc):
    start = m_.start()
    depth, i = 0, bibsrc.index('{', start)
    for j in range(i, len(bibsrc)):
        if bibsrc[j] == '{':
            depth += 1
        elif bibsrc[j] == '}':
            depth -= 1
            if depth == 0:
                break
    entries[m_.group(2)] = bibsrc[start:j + 1]
missing = sorted(k for k in keys if k not in entries)
bib_out = []
for k in sorted(keys):
    if k not in entries:
        continue
    e = entries[k]
    # biblatex -> BibTeX field/type names (apacite reads BibTeX only)
    e = re.sub(r'^@software\s*\{', '@misc{', e, flags=re.I)
    e = re.sub(r'^@online\s*\{', '@misc{', e, flags=re.I)
    e = re.sub(r'^@report\s*\{', '@techreport{', e, flags=re.I)
    e = re.sub(r'\bjournaltitle(\s*=)', r'journal\1', e)
    if not re.search(r'\byear\s*=', e):
        e = re.sub(r'\bdate(\s*=\s*\{?)(\d{4})[^,}\n]*', r'year\1\2', e)
    bib_out.append(e)

# ---------------------------------------------------------------- write
for path, txt in ((OUT_MAIN, main_tex), (OUT_SI, si_tex)):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(txt)
with open(OUT_BIB, 'w', encoding='utf-8', newline='\n') as f:
    f.write('% Subset of references.bib cited by nGibbsPaper(.tex, _SI.tex). GENERATED -- biblatex\n'
            '% types/fields mapped to BibTeX (@software/@online -> @misc, journaltitle -> journal, date -> year).\n\n')
    f.write('\n\n'.join(bib_out) + '\n')

for cls in ('agujournal2019.cls', 'agutexSI2019.cls'):
    src = os.path.join(HERE, 'agu_template', cls)
    if os.path.exists(src):
        shutil.copy(src, os.path.join(W, cls))

# ---------------------------------------------------------------- changelog
used = set()
for a, b, d, _ in MOVES:
    used.update(range(a, b + 1))
unplaced = [i for i in range(1, len(body) + 1)
            if i not in used and body[i - 1].strip() and not body[i - 1].lstrip().startswith('%')]

with open(OUT_LOG, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Chapter 4 -> G-Cubed port: block map\n\n')
    f.write('Generated by `build_paper_from_chapter4.py`. Source: `Chapter4/Writing/Chapter4_main_body_text.tex` '
            '(2237 lines, 2026-11-24 05:36 UTC). Text is moved verbatim; no sentence was reworded or added.\n\n')
    f.write('## Markup-only changes applied to every block\n\n'
            '- natbib -> apacite: `\\citep`->`\\cite`, `\\citet`->`\\citeA`, `\\citealp`->`\\citeNP`, '
            '`\\citep[e.g.,][]{}`->`\\cite<e.g.,>{}`\n'
            '- `\\input{}` of tables and generated macro files inlined (macros moved to the preamble)\n'
            '- `landscape`+`figure[p]`/`table[p]` -> `sidewaysfigure`/`sidewaystable`\n'
            '- `\\lstinputlisting` / `\\cachedoutput` -> inline `lstlisting` (SI only)\n'
            '- `\\IfFileExists{..}{\\includegraphics..}{..}` -> `\\includegraphics`\n'
            '- headings promoted one level when a block became top-level SI text; SI blocks that lost their '
            'parent heading are placed under a copy of that original heading\n'
            '- the split image/caption floats of the Earth-profile phase figure rejoined into one float (SI)\n'
            '- "Code and Data Availability" heading -> AGU "Open Research"\n'
            '- full-line comments dropped\n\n')
    f.write('## Block map (thesis line ranges)\n\n| Lines | Destination | Content |\n|---|---|---|\n')
    for a, b, d, note in sorted(MOVES):
        f.write(f'| {a}-{b} | {d} | {note} |\n')
    f.write('\n## Not carried over\n\n')
    f.write('- Chapter title page material: `chapter4_contributions.tex` (CRediT statement -> AGU submission form; '
            'the "Generative AI ... front matter" sentence must become an AGU Methods disclosure).\n')
    if unplaced:
        f.write('- Non-comment thesis lines not placed in either document: '
                + ', '.join(str(i) for i in unplaced) + '\n')
    if missing:
        f.write('\n## Citation keys not found in references.bib\n\n' + ', '.join(missing) + '\n')

print('main  :', OUT_MAIN)
print('SI    :', OUT_SI)
print('bib   :', OUT_BIB, f'({len(bib_out)} entries; missing: {missing})')
print('log   :', OUT_LOG)
print('unplaced non-comment lines:', unplaced)
