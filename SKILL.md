---
name: journal-figure-craft
description: >-
  Eliminate "AI-generated" visual clichés in scientific figures by mining real,
  open-license plotting scripts from published top-journal replication packages
  (GitHub / Zenodo / OSF), generating 3 distinct publication-native visual
  variants on the user's audited data, verifying objective 1:1 A4 technical
  hygiene on all 3 variants, and presenting ALL candidate variants directly to
  the user for human selection (NEVER auto-selecting a winner via machine
  scoring). Use for ALL main figures in Ecological Economics, JEEM, LUP, WRR,
  Nature, Nature Cities, NEE, One Earth, MEE, Global Change Biology, and Applied
  Geography.
---

# Journal Figure Craft — Real-Literature Replication Mining & Human-Selected Multi-Variant Workflow

## Why This Skill Exists
Default LLM-generated Matplotlib charts instantly trigger an **"AI-generated" ("AI感太重")** red flag for experienced journal editors and advisors: gradient header banners, rounded KPI cards, floating callout boxes with drop shadows, cramped 4–6 panel grids with tiny 6–7 pt text, garish default palettes, and dashboard/PowerBI styling. Real top-journal papers (*Ecological Economics*, *JEEM*, *WRR*, *Nature*, *MEE*, *GCB*) use quiet, understated, razor-clean visual grammar.

This skill replaces blank-canvas LLM plotting with a strict **4-Step Replication-Mining & User-Selected Multi-Variant Workflow**.

---

## Step 1: Mine Real Open-License Journal Replication Code First
**NEVER draw a main publication figure from a blank canvas.**

1. Run the bundled open-source replication miner (`scripts/search_replication_plots.py`) or `search_web` targeting `site:github.com` / `zenodo.org` to locate **2–4 real open-license (MIT / BSD / Apache-2.0 / CC-BY / CC0) replication repositories** from recent 2021–2026 papers in the **exact target journal** matching your chart type:
   - *Econometrics / Environmental Economics (`Ecological Economics`, `JEEM`, `REStat`)*: event-study DiD plots (`fixest::iplot`-style), coefficient forest plots, quantile regression ribbons, decomposition bars, spatial maps.
   - *Hydrology (`Water Resources Research`, `HESS`, `JoH`)*: hydrographs, partial-identification envelope ribbons, basin attribution maps, stress-test curves.
   - *Movement Ecology (`MEE`, `GCB`, `Nature Ecology & Evolution`)*: step-selection kernel calibration, UD/corridor maps, out-of-distribution generalization dot-whisker grids.
2. Inspect the actual `.py` or `.R` plotting scripts from those repositories (respecting open licenses; never copying copyrighted figures or data) to extract concrete visual idioms:
   - Exact spine/grid/tick geometry (`linewidth`, tick length, outward vs. inward ticks)
   - Muted journal color hex codes (max 3–4 restrained tones)
   - Error-bar & confidence-band conventions (e.g., thin `0.9–1.2 pt` CIs, `alpha=0.16–0.22` shaded ribbons, zero clunky oversized end-caps)
   - Panel label style (`a`, `b` bold lowercase outside top-left for *Nature*; `(a)`, `(b)` for *EE* / *WRR*)
   - Legend style (frameless `frameon=False` or direct end-of-curve labels)
3. Log the mined open-license inspiration repositories (repo URL + license + extracted style elements) in `figure_candidates/STYLE_PROVENANCE.md`.

---

## Step 2: Hard "Anti-AI-Slop" Ban List & Physical Typography Floor

### Strictly BANNED ("AI感" Instant Rejects)
- **NO** colored gradient banners, dark title headers, or poster/dashboard framing inside figures.
- **NO** rounded KPI stat cards, floating shadow boxes, pill badges, or emoji/decorative icons inside data figures.
- **NO** generative-AI raster/bitmap imagery inside formal journal figures or Elsevier Graphical Abstracts (100% pure deterministic vector code only!).
- **NO** cramped 4-panel or 6-panel micro-subplots with tiny text (`max_panels_per_figure <= 2–3`, prefer 1–2 spacious panels).
- **NO** heavy gray background fills, heavy boxed legends, rainbow/jet colormaps, or thick black borders around bars.
- **NO** repeating the same full table of numbers inside both a figure and a main-text table (strict Figure–Table non-redundancy!).

### Mandatory Print-Scale Standards (1:1 Zero-Scaling Physical Dimensions)
- **Exact Physical Width (`1.000×` Zero-Scaling Rule)**: Match the exact printable text-column width of the manuscript — for standard **ISO A4 (`210 × 297 mm`) with `25.4 mm` margins**, fix the canvas at **`159.2 mm` (`6.27 in`)** (or `163 mm` for `23.5 mm` LaTeX margins / `88 mm` single-column), **avoid `bbox_inches="tight"` implicit rescaling** (use explicit `subplots_adjust` / `constrained_layout`), and embed at exact `1.000×` width so printed `pt` == matplotlib `pt`!
- **Default Typeface (Global Standard)**: Use **Times New Roman** (`times.ttf`/`timesbd.ttf`/`timesi.ttf` on Windows, `Liberation Serif` fallback on Linux; `pdf.fonttype = 42`, `mathtext.fontset = "stix"`) by default across ALL figures unless the target journal or user explicitly mandates a sans-serif font.
- **Standard Print Font Ladder (at `1.000×` Scale)**:
  - Panel tags (`(a)`, `(b)` or `a`, `b`): **`12.0 pt`** bold (小四)
  - Axis labels & subplot titles: **`10.5 pt`** (五号)
  - Tick labels: **`9.0 pt`** (小五)
  - Legend & direct in-plot annotations: **`8.5–9.0 pt`**, used sparingly (≤ 2–3 clean callouts per panel, zero clutter!)
- **Clean Axes & Whitespace**:
  - Pure `#FFFFFF` background; remove top & right spines (`top=False, right=False`); axis spines `0.7–0.8 pt` `#222222`; subtle horizontal gridlines (`#E5E7EB`, `0.45 pt`, dashed/dotted) ONLY when they aid reading exact values.
  - Export **TrueType vector PDF** (`pdf.fonttype = 42`) + **600 DPI RGB PNG** (or 300 DPI for multi-panel previews).

---

## Step 3: Generate 3 Distinct Candidate Variants ("画多版、交用户亲选")
For EVERY main figure in a paper, generate **3 genuinely distinct, publication-native visual variants** from the exact same frozen audited CSVs (saved in `figure_candidates/FigX_variant_{A,B,C}.png/.pdf`):

1. **Variant A — *Econometrics / JEEM–EE Minimalist***:
   - Inspired by top economics replication packages (`R/fixest`, `Stata/coefplot`, `ggplot2::theme_classic`).
   - Ultra-clean white canvas, crisp hollow/filled circle-and-diamond markers, zero vertical gridlines, thin `0.8 pt` dashed zero reference line, understated slate/navy/burgundy two-tone palette, frameless top-left legend.
2. **Variant B — *Nature / Science Editorial Precision***:
   - Inspired by *Nature* / *Nature Cities* / *Nature Sustainability* / *PNAS* open GitHub figure scripts.
   - Muted colorblind-safe palette (e.g., deep teal `#1B6B63`, muted terracotta `#C45A3B`, slate blue `#3B6E9C`, warm gray `#7A8694`), soft shaded 95% CI ribbons (`alpha=0.18`), direct inline curve/bar labels replacing boxed legends, bold lowercase `a`, `b` panel tags in upper-left margin.
3. **Variant C — *Spatial / Multi-Scale WRR–MEE Journal Classic***:
   - Inspired by *Water Resources Research* / *Methods in Ecology and Evolution* replication scripts.
   - Subtle light-gray facet header strips (`#F3F4F6`, no dark borders), clean half-violin / raincloud or dot-interval uncertainty encoding, thin horizontal zero/threshold rules, clean scientific units (`°C`, `CNY m⁻²`, `nats`).

---

## Step 4: Objective Technical QA ONLY & Mandatory User Selection Gate (NO Machine Aesthetic Judging!)
1. **Objective Technical Defect Check (on ALL 3 Variants)**:
   - Inspect all 3 candidate PNGs/PDFs (`Variant A`, `Variant B`, `Variant C`) via `read_file` **solely** to verify hard technical correctness:
     * `159.2 mm` exact 1:1 ISO A4 width (`451.276 pt`), `pdf.fonttype = 42`, `0` embedded bitmaps;
     * `0` overlapping text, `0` clipped labels/legends, `100%` A4 print legibility;
     * `100%` exact numerical match to audited CSVs and zero Figure–Table redundancy.
   - Fix any technical defect so **every** candidate variant is clean and ready for publication.
2. **STRICT BAN on Machine Winner Selection**:
   - **NEVER** score variants to auto-pick a single winner on your own or hide unselected variants!
3. **Present ALL Candidate Variants to the User & Wait for Decision**:
   - Surface **all 3 variants (`Variant A`, `Variant B`, `Variant C`)** side-by-side to the user (clickable `file:///` links + a visual comparison gallery/carousel artifact with copies staged in the conversation's artifact directory), briefly noting each variant's visual grammar and mined replication source neutrally.
   - **Wait for the user's explicit selection** (including per-figure mix-and-match such as `A/B/C` per figure or hybrid element combinations) before promoting the chosen variant(s) to official `FigX.pdf/.png`!
4. **Final Mandatory Gate (After User Selection)**: After compiling the manuscript PDF with the user-chosen figures, render the **actual A4 PDF pages containing figures** to PNG and inspect them visually to confirm exact 1:1 A4 layout!
