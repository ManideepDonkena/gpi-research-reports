# Student-Specific Assessment & Big Five Comparison - Walkthrough

## Overview
A specialized version of the assessment interface designed for students. It combines **Student-Tailored Guna Items** (Likert), **Big Five (BFI-10)** items, and a subset of **Stealth Scenarios** to validate the Guna framework against modern personality theory.

**New Feature**: The system now implicitly tracks behavioral metadata (Time, Cursor Movement, Hesitation) to find novel correlations with personality traits.

## Components

### 1. Web Interface (`student-assessment/`)
- **Theme**: Clean, academic light-theme.
- **Flow**: Demographics -> Student Guna Items -> Big Five -> Scenarios -> Results.
- **Behavioral Tracking**:
  - **Cursor Distance**: Total pixels moved by mouse (Proxy for restlessness/activity).
  - **Time Taken**: Milliseconds per section (Proxy for impulsivity vs deliberation).
  - **Answer Changes**: Count of changed answers (Proxy for hesitation/uncertainty).

### 2. Hypothesis Testing Pipeline (`student-assessment/analysis/`)
- **`generate_student_data.py`**:
  - Generates 200 dummy profiles.
  - Simulates Guna-Big Five correlations.
  - **Simulates Behavioral Metadata**: e.g., High Rajas = High Cursor Movement + High Answer Changes.
- **`run_comparison.py`**:
  - Scores Guna & Big Five.
  - **Correlates Behavior**: Checks if behavioral signals match Guna traits.
  - Generates `correlation_heatmap.png`.

## Interpretation of Results
The pipeline tests core hypotheses + new behavioral insights:
1. **H1 (Sattva)**: Correlates positively with *Conscientiousness*.
2. **H2 (Rajas)**: Correlates positively with *Neuroticism* & *Extraversion*.
3. **H3 (Tamas)**: Correlates negatively with *Openness*.
4. **B1 (Behavior)**: **Rajas** correlates with *High Cursor Distance* (Restlessness).
5. **B2 (Behavior)**: **Tamas** correlates with *Long Response Time* (Lethargy).

## How to Run
### Start the Interface
```bash
python start_server.py
```

### Run Validation Analysis
```bash
cd student-assessment/analysis
python generate_student_data.py  # Generate data with behavioral signals
python run_comparison.py         # Analyze correlations
```

## Example Analysis Output
```text
B1: Rajas ~ Cursor Dist:       r = 0.52 (Expected > 0) [PASS]
B2: Tamas ~ Time Taken:        r = 0.45 (Expected > 0, slow) [PASS]
```
