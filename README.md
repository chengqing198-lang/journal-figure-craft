# Journal Figure Craft (`v1.0.0`)

<p align="center">
  <img src="assets/social_preview.png" alt="Journal Figure Craft v1.0.0" width="100%">
</p>

**Eliminate "AI-Generated" Infographic Clichés by Mining Open-License Top-Journal Replication Scripts & Presenting 3 Publication-Native Variants (`A / B / C`) for Human Selection**  
**基于顶刊开源复现包（GitHub / Zenodo）视觉语法挖掘与三候选版式（`Variant A/B/C`）人工亲选的科研主图精制技能**

[![License: MIT](https://img.shields.io/badge/License-MIT-005C47.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-v1.0.0-FD550A.svg)](SKILL.md)
[![Selection](https://img.shields.io/badge/Aesthetic%20Gate-Human--First%20Selection-1E293B.svg)](SKILL.md)

---

## Why `journal-figure-craft`?

Blank-canvas LLM Matplotlib figures carry unmistakable "AI infographic" tells—gradient banners, rounded KPI cards, drop-shadow callouts, cramped 6-panel micro-grids, and garish default palettes—that experienced editors at *Nature*, *Ecological Economics*, *JEEM*, *Water Resources Research*, *MEE*, and *Global Change Biology* spot immediately.

`journal-figure-craft` replaces blank-canvas plotting with a **4-step empirical replication-mining and human-selected multi-variant workflow**:

1. **Step 1 · Mine Open-License Journal Replication Scripts First (`scripts/search_replication_plots.py`)**: Query GitHub and Zenodo (`MIT` / `BSD` / `Apache-2.0` / `CC-BY` / `CC0`) for authentic `.py` / `.R` plotting code from 2021–2026 papers in the target journal, recording exact spine/tick geometry, muted palettes, CI alpha conventions, and license provenance in `STYLE_PROVENANCE.md`.
2. **Step 2 · Hard Anti-AI-Slop Ban List & `1:1` ISO A4 Physical Typography (`159.20 mm`)**: Pure `#FFFFFF` vector PDF (`pdf.fonttype = 42`), embedded Times New Roman (`12 pt` panel tags, `10.5 pt` axis titles, `9.0 pt` ticks), open top/right spines, zero generative-AI bitmaps, and strict Figure–Table non-redundancy.
3. **Step 3 · Render 3 Distinct Publication-Native Candidate Variants (`Variant A / B / C`)**:
   - **Variant A (*Econometrics / JEEM–EE Minimalist*)**: `fixest` / `coefplot` classic geometry, hollow/filled markers, thin `0.8 pt` zero reference rule, frameless legend.
   - **Variant B (*Nature / Science Editorial Precision*)**: Muted colorblind-safe palette (`#1B6B63`, `#C45A3B`, `#3B6E9C`), soft `alpha=0.18` CI ribbons, direct inline curve labels, lowercase bold `a, b` tags.
   - **Variant C (*Spatial / Multi-Scale WRR–MEE Classic*)**: Subtle `#F3F4F6` facet strips, half-violin / dot-interval uncertainty encoding, clean physical units.
4. **Step 4 · Objective Technical QA Only & Mandatory Human Selection**: Verify `0` text overlaps, `0` clipped labels, and `100%` numerical fidelity across all 3 candidates—**never** auto-crowning a winner by machine aesthetic scoring—and present all 3 side-by-side for author choice.

---

## Quick Start

```bash
# Install skill into your coding agent
git clone https://github.com/chengqing198-lang/journal-figure-craft.git ~/.agents/skills/journal-figure-craft

# Search open-license GitHub & Zenodo replication plotting scripts
python -B scripts/search_replication_plots.py --query "Ecological Economics event study matplotlib" --limit 6
python -B scripts/search_replication_plots.py --query "Water Resources Research hydrograph ggplot2" --lang R --limit 6
```

---

## Citation & License

Released under the [MIT License](LICENSE). See [`CITATION.cff`](CITATION.cff) (`ORCID: 0009-0005-4884-3861`).
