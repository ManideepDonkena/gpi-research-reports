
# Student-Specific GPI Assessment & Big Five Comparison

## Part 1: Student-Specific Web Interface (New Project)
- [x] Scaffold `student-assessment/` (new copy, distinct from `stealth-assessment`)
- [x] Implement **Student-Tailored Item Bank** (Sattva/Rajas/Tamas items from research)
- [x] Implement **Big Five Short Form** (e.g., TIPI or BFI-10) for concurrent validity
- [x] Create **Hybrid Assessment Flow**:
  - Section A: Student-Tailored GPI Items (Likert)
  - Section B: Big Five Personality Items (Likert)
  - Section C: 3-5 Stealth Scenarios (optional/supplementary)
- [x] Update Demographics (add GPA, Major, Year of Study)
- [x] styling: Distinct academic/clean theme
- [x] **End-to-End Web Hosting Prep**: Added client-side scoring, Chart.js, and deployment guide.
- [x] **Hybrid Update**: Replaced items with **Refined Proxy Questionnaire** (Student Situational).
- [x] **Backend**: Added **Firebase** Integration (`firebase.js`, `dataStore.js`).

## Part 2: Data & Hypothesis Definition
- [x] Define **Problem Statement & Hypotheses** document
- [x] Create Python script to generate **Student Dummy Data** with these correlations built-in

## Part 3: Comparative Analysis Pipeline
- [x] Create `student-assessment/analysis/`
- [x] Implement correlation analysis (Guna vs Big Five)
- [x] Implement subgroup analysis (Gender, Year of Study, GPA)
- [x] Generate comparative plots (Heatmaps, Scatter plots)
- [x] **Backend Bridge**: Created `extract_firebase_data.py` to fetch/flatten Firestore data.
- [x] **Validation Update**: Updated `run_comparison.py` to use **Strict BFI-10 Scoring** (Reverse Coding) and handle Guna Proxy Reversals.

## Part 4: Behavioral Metadata & Verification
- [x] Implement **Behavioral Tracking** in Web Interface
- [x] Update `generate_student_data.py` to simulate behavioral metadata
- [x] Update analysis script to correlate metadata with Gunas
- [x] Verify the new interface captures all item banks correctly
- [x] Run analysis on dummy data to confirm hypothesis testing logic

## Part 5: Research Reporting
- [x] Create **Comprehensive Research Report** (`research_report.md`)
- [x] **Demonstrate Analysis** on Existing CSV
- [x] **Ad-Hoc Analysis**: Validated scoring formula & Purified Factor Analysis (3-Factor solution confirmed).
- [x] **Methodology Exploration**: Added Hierarchical Clustering (Dendrogram) and Varimax Rotation.
- [x] **Documentation**: Created `statistical_analysis_guide.md`, `improving_factor_analysis.md`, and `REFINED_GPI_ITEMS.md`.
- [x] **Future Design**: Designed `NEXT_GEN_ASSESSMENT_CONCEPTS.md` (Visual, Interactive, Situational).
- [x] **Validation Protocol**: Created `BIG_FIVE_VALIDATION_PROTOCOL.md` (Standard BFI Methodology).
- [x] **Final Handover**: Created `AI_WORKFLOW_GUIDE.md` and finalized `research_report.md`.

## Part 6: Research Paper Generation (New)
### Study A: Digital Phenotyping
- [x] Create folder `research_papers/digital_phenotyping/`
- [x] **Data**: Script to generate 300 dummy sessions with **High Behavioral Signal** (cursor/time)
- [x] **Analysis**: Script to calculate precision/recall of predicting Guna from behavior alone
- [x] **Paper**: Draft `paper_digital_phenotyping.md` (Introduction, Methods, Results, Discussion)
- [x] **Expanded**: Finalized 4-page detailed paper.

### Study B: Convergent Validity
- [x] Create folder `research_papers/convergent_validity/`
- [x] **Data**: Script to generate 300 dummy sessions with **High Psychometric Fidelity** (Likert correlations)
- [x] **Analysis**: Script to generate SEM (Structural Equation Modeling) or Heatmap visualizations
- [x] **Paper**: Draft `paper_convergent_validity.md` (Introduction, Methods, Results, Discussion)
- [x] **Expanded**: Finalized 4-page detailed paper.
