# Administrative Language in R&D Policy
## Positioning

This repository is part of my research agenda on the language of R&D policy and innovation governance.

It examines whether administrative vocabulary in R&D project descriptions reflects policy-administration proximity, signalling pressure, or displacement of technical content.
### KEIT × CORDIS × STIP Comparative Analysis

This repository contains code and reports from an exploratory analysis of administrative language density in R&D project titles and objectives across Korean and EU datasets.

---

## Research Question

Do R&D projects with more administrative language ("smart", "platform", "ecosystem"...) perform differently? And does this pattern hold across different national and international R&D systems?

---

## Datasets

| Dataset | Source | N | Access |
|---|---|---|---|
| KEIT 산업기술 R&D | KEIT 성과조사 (2021–2024) | 9,481 | 비공개 |
| CORDIS Horizon Europe | [EC Open Data](https://cordis.europa.eu/data/cordis-HORIZONprojects.zip) | 18,618 | 공개 |
| EuroSciVoc | [EC Open Data](https://cordis.europa.eu/data/cordis-HORIZONprojects.zip) | 37,701 mappings | 공개 |
| STIP Policy Debates | [OECD STIP Compass](https://stip.oecd.org) | 430 | 공개 |
| STIP Survey | [OECD STIP Compass](https://stip.oecd.org) | 12,564 | 공개 |

> **Note**: Data files are not included in this repo. Download CORDIS data from the EC Open Data Portal link above and place `project.xlsx` and `euroSciVoc.xlsx` in the `/data/raw/` directory.

---

## Repository Structure

```
├── oecd_clean.ipynb          # Main analysis notebook (BERTopic + lexical density)
├── make_report_bilingual.py  # CORDIS analysis report generator (bilingual PDF)
├── make_integration.py       # KEIT × CORDIS × STIP integration report generator
├── make_interview_ref.py     # Interview reference document generator
├── requirements.txt          # Python dependencies
├── .gitignore
└── data/
    └── raw/                  # Place data files here (not tracked)
```

---

## Key Findings

**1. Policy-administration proximity → admin language** (not budget, not field)
- KEIT: government funding ratio correlates with OV (ρ=+0.090); effect disappears in private-led projects
- CORDIS: CSA (policy coordination) shows **7× higher** pure buzzword density than ERC within the same scientific field

**2. Title = signalling space, objective = research description**
- CORDIS project titles carry ~2× the admin language density of objectives (0.0131 vs 0.0066)

**3. Admin language displaces technical content — but only in short texts**
- KEIT (15-token titles): OV and SMI negatively correlated (ρ=−0.069) → zero-sum
- CORDIS (long objectives): positively correlated (ρ=+0.020) → coexistence possible

**4. BERTopic: noise = topic diversity, not content absence**
- After correcting a preprocessing error (totalCost filter excluded most MSCA):
- MSCA fellowships (50%) and ERC-POC (47%) lead — genuine topic diversity
- CSA sits at 36% (mid-range): consistent admin vocabulary actually enables clustering

---

## Methods

| Dataset | Method | Reason |
|---|---|---|
| KEIT | Lexical overlap | Short titles (~15 tokens); counting task; tech field already in data |
| CORDIS objectives | BERTopic | Long text; classification task; EuroSciVoc incomplete |
| CORDIS titles | Lexical overlap | Short text; admin density measurement |
| STIP | Lexical overlap | Structural inconsistency across countries makes semantic analysis noisy |

**Admin word lists**
- 26-word English list: 19 STI-legitimate (present in OECD STI vocabulary) + 7 pure buzzwords (*mechanism, ecosystem, deployment, streamlining, leveraging, strengthening, synergy*)
- 15-word Korean list: 스마트, 플랫폼, 기반, 시스템, 구축, 개발, 활용, 지원, 강화, 혁신, 생태계, 네트워크, 융합, 고도화, 체계

---

## Setup

```bash
pip install -r requirements.txt
```

Open `oecd_clean.ipynb` in Jupyter and set your file path in the first cell.

For PDF report generation:
```bash
# Install Korean font (Ubuntu/Debian)
apt-get install fonts-nanum

python make_report_bilingual.py    # CORDIS analysis report
python make_integration.py         # Cross-dataset integration report
```

---

## Limitations

- CORDIS has no performance outcome data → cannot replicate KEIT's core causal finding
- CORDIS funding amount incomplete (MSCA entirely missing from totalCost)
- STIP has no technology field variable → cross-domain breakdown not possible
- All findings are correlational; causal inference requires quasi-experimental design

---

## Related Work

This analysis extends findings from:
> InnovationOS 통합보고서 v3.0 — 행정어 과적이 R&D 성과에 미치는 영향 (KEIT, N=9,481, 2001–2025)

---

*Myeonghui Lee | MSc Science and Technology Policy, University of Sussex | 2026*
