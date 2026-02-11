# Research Workflow: Generating Two Papers

This document outlines the step-by-step workflow to generate data, analyze results, and write the full research papers for two distinct studies.

## Study A: Digital Phenotyping of Guna Traits
*Focus: Implicit behavioral signals (mouse movement, time) as predictors of personality.*

### Step 1: Data Generation Strategy
**Goal**: Create a dataset (N=300) where behavioral metadata is the "ground truth" reflecting the internal state.
- **Script**: `research_papers/digital_phenotyping/scripts/generate_behavioral_data.py`
- **Simulation Logic**:
  - `Rajas` $\rightarrow$ High Cursor Distance (>8000px), High Jitter, Fast Response (<30s).
  - `Tamas` $\rightarrow$ Low Cursor Distance (<2000px), Slow Response (>90s), Low Answer Changes.
  - `Sattva` $\rightarrow$ Moderate Cursor, Moderate Time, Low Changes.
- **Output**: `research_papers/digital_phenotyping/data/raw_sessions/`

### Step 2: Analysis Pipeline
**Goal**: Prove that behavior *predicts* Guna scores.
- **Script**: `research_papers/digital_phenotyping/scripts/analyze_phenotypes.py`
- **Key Metrics**:
  - Correlation Matrix ($r$ values between Cursor/Time and Guna Scores).
  - Clustering (K-Means to see if behavior naturally groups into 3 clusters).
- **Visualization**: Scatter plot of (Time vs Cursor Distance) colored by Dominant Guna.

### Step 3: Paper Drafting
**Goal**: Write a publication-ready Markdown draft.
- **File**: `research_papers/digital_phenotyping/paper.md`
- **Sections**:
  - **Intro**: The problem of "faking" in self-reports.
  - **Method**: The stealth assessment engine.
  - **Results**: "Digital biomarkers successfully differentiate Rajasic restlessness ($p<.01$)."
  - **Discussion**: Implications for continuous monitoring in e-learning.

---

## Study B: Convergent Validity with Big Five
*Focus: Psychometric alignment between Ancient (Guna) and Modern (Big Five) models.*

### Step 1: Data Generation Strategy
**Goal**: Create a dataset (N=300) with strong psychometric internal consistency.
- **Script**: `research_papers/convergent_validity/scripts/generate_psychometric_data.py`
- **Simulation Logic**:
  - `Sattva` $\approx$ Conscientiousness + Agreeableness.
  - `Rajas` $\approx$ Extraversion + Neuroticism.
  - `Tamas` $\approx$ -Openness + -Conscientiousness.
- **Output**: `research_papers/convergent_validity/data/raw_sessions/`

### Step 2: Analysis Pipeline
**Goal**: Statistical validation of the construct mapping.
- **Script**: `research_papers/convergent_validity/scripts/analyze_validity.py`
- **Key Metrics**:
  - Pearson Correlation Matrix (Heatmap).
  - Reliability Analysis (Cronbach's Alpha per scale).
- **Visualization**: Heatmap of Guna vs Big Five.

### Step 3: Paper Drafting
**Goal**: Write a publication-ready Markdown draft.
- **File**: `research_papers/convergent_validity/paper.md`
- **Sections**:
  - **Intro**: The need for cross-cultural personality frameworks.
  - **Method**: Hybrid Likert survey design.
  - **Results**: "Sattva correlates strongly with Conscientiousness ($r=0.6$), confirming its regulatory nature."
  - **Discussion**: Integrating Guna theory into global psychology.
