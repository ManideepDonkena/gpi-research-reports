# AI Workflow & Technical Context Guide
**Project**: Student-Specific Guna Personality Inventory (GPI) & Big Five Validation
**Status**: Ready for Pilot Deployment

---

## 1. Project Objective
The goal is to modernize the ancient Indian "Triguna" personality model (Sattva, Rajas, Tamas) by:
1.  **Validating it** against the modern "Big Five" (OCEAN) model.
2.  **Reducing Bias** using a "Stealth" assessment (Behavioral metadata) and "Proxy" questions (Situational).
3.  **Deploying it** as a student-friendly web app with cloud data collection.

---

## 2. Architecture Overview

### A. The Frontend (`student-assessment/`)
*   **Technology**: Vanilla JS + Chart.js + Firebase.
*   **Key Files**:
    *   `src/items.js`: Contains the **Refined Proxy Questionnaire** (SI/Behavioral items) and BFI-10 items.
    *   `src/dataStore.js`: State management. Auto-saves to Firebase on completion.
    *   `src/firebase.js`: Handles Firestore connection (Needs API Keys).
    *   `src/engine.js`: Scoring logic (Reverse coding handled here for display, but raw data sent to DB).

### B. The Backend/Analysis (`student-assessment/analysis/`)
*   **Technology**: Python (Pandas, Scikit-learn, Matplotlib).
*   **Key Scripts**:
    *   `extract_firebase_data.py`: Connects to Firestore, downloads all sessions, and flattens them into a CSV/DataFrame.
    *   `run_comparison.py`: The Main Analysis Engine.
        *   **Inputs**: JSON data (from Firebase or Dummy).
        *   **Logic**: Applies **Strict BFI-10 Scoring** (Reverse codes 5 items) and **Guna Proxy Reversals** (S14, R15).
        *   **Outputs**: Correlation Matrix (Heatmap) proving Convergent Validity.

---

## 3. Workflow & Script Context (The "Why")

### Phase 1: Item Refinement
*   **Context**: The original 80 items were too abstract ("I am truthful").
*   **Action**: We ran `gpi_refined_analysis.py` (Factor Analysis) to find the best 58 items.
*   **Result**: We then converted these into **Proxy Questions** (Situational) in `items.js` to reduce social desirability bias.

### Phase 2: Validation Strategy
*   **Context**: We need to prove "Sattva" isn't pseudo-science.
*   **Action**: We verify it against the "Big Five".
*   **Hypothesis**:
    *   Sattva $\approx$ Conscientiousness + Agreeableness.
    *   Rajas $\approx$ Extraversion + Neuroticism.
    *   Tamas $\approx$ -Openness + Neuroticism.
*   **Script**: `run_comparison.py` calculates these specific correlations to prove the hypothesis.

### Phase 3: Behavioral "Stealth" Metrics
*   **Context**: Users lie on surveys.
*   **Action**: We track **Cursor Distance** and **Reaction Time** in `dataStore.js`.
*   **Hypothesis**: Rajasic students will move the mouse more (fidgety) and click faster (impulsive).

---

## 4. How to Continue This Work (Instruction Set)

If you are an AI agent picking up this task, follow this sequence:

1.  **Data Collection**:
    *   Wait for 50-100 real students to take the test.
    *   Run `python analysis/extract_firebase_data.py`.
2.  **Analysis**:
    *   Run `python analysis/run_comparison.py`.
    *   Check `correlation_heatmap.png`.
3.  **Optimization**:
    *   If **Sattva vs Conscientiousness** correlation is $< 0.3$, the Sattva items are too vague. Refine `items.js`.
    *   If **Behavioral Correlations** are weak, increase the sensitivity of the tracker in `dataStore.js`.

---

## 5. Critical Differences (Don't Get Confused)
*   **Old vs New**:
    *   `gpi_enhanced_analysis.py` = OLD pipeline for the original 80 items.
    *   `gpi_refined_analysis.py` = NEW pipeline for the 58 refined items.
*   **Scoring**:
    *   **Display Score** (Frontend): Calculated purely for feedback.
    *   **Analysis Score** (Python): Calculated from RAW data with strict reverse coding. **Trust the Python score.**
