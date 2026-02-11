# Guide to Statistical Terms & Methodology: Guna Personality Inventory (GPI)

This document explains the statistical concepts used in the `gpi_enhanced_analysis.py` script. It provides definitions for the metrics, what they mean, and how to interpret them.

---

## 1. Reliability Metrics (Consistency)
*These metrics measure how "consistent" or "stable" the questionnaire is. If a person takes it twice, would they get the same score?*

### **Cronbach's Alpha ($\alpha$)**
*   **Definition**: The most common measure of internal consistency. It checks if all questions in a scale (e.g., "Sattva") are measuring the same underlying concept.
*   **Interpretation**:
    *   $> 0.90$: Excellent
    *   $> 0.80$: Good (Target for research)
    *   $> 0.70$: Acceptable
    *   $< 0.60$: Poor (Items need revision)
*   **"Alpha if Item Deleted"**: Shows what the Alpha *would* be if we removed a specific question. If removing a question *increases* the Alpha, that question is likely "bad" or "confusing."

### **Split-Half Reliability**
*   **Definition**: We split the questions into two random halves (e.g., evens vs. odds) and correlate the scores.
*   **Why use it?**: It’s a good backup check. If Split-Half is high but Alpha is low, it might mean the test is too long or repetitive.

### **McDonald's Omega ($\omega$)**
*   **Definition**: A modern alternative to Alpha. It assumes that items can vary in how meaningful they are (unlike Alpha, which treats all items equally).
*   **Interpretation**: Similar to Alpha. A high Omega (> 0.70) confirms the scale is reliable.

---

## 2. Item Quality (Diagnostics)
*These metrics tell us if a specific question is working correctly.*

### **Corrected Item-Total Correlation ($r_{it}$)**
*   **Definition**: The correlation between a *single question's score* and the *total score* of its category (excluding that question itself).
*   **Interpretation**:
    *   **High ($> 0.30$)**: Good item. People who score high on Sattva generally agree with this Sattva question.
    *   **Low ($< 0.20$)**: Weak item. The question might be confusing or unrelated.
    *   **Negative (< 0)**: **Critical Error**. This usually means the question is "Reverse Coded" (e.g., asking "I hate structure" on a "Conscientiousness" scale) but wasn't flipped in the analysis. Or the question is completely misunderstood.

---

## 3. Factor Analysis (Validity)
*These tests check if the "Structure" of the test (3 Gunas) actually exists in the data, or if the questions are just a random jumble.*

### **KMO (Kaiser-Meyer-Olkin) Measure**
*   **Definition**: A "Sampling Adequacy" test. It checks if the data is suitable for Factor Analysis.
*   **Interpretation**:
    *   $> 0.80$: Great (The data is very structured).
    *   $< 0.50$: Unacceptable (The data is too messy to analyze).

### **Bartlett's Test of Sphericity ("Barlet X square")**
*   **Definition**: A statistical test (Chi-Square, $\chi^2$) to check if there are *any* correlations at all in the data.
*   **Interpretation**: We look for a **p-value < 0.05**. This means "Yes, the questions are related to each other, so we can look for factors." If p > 0.05, the data is random noise.

### **Eigenvalues & Scree Plot**
*   **Definition**: An "Eigenvalue" represents the *amount of information* (variance) captured by a single Factor.
*   **Scree Plot**: A line graph of Eigenvalues. We look for the "Elbow" or drop-off point. The number of dots *before* the drop-off suggests the number of real personality traits found.
*   **Kaiser Criterion**: Keep factors with Eigenvalue > 1.0.

### **Parallel Analysis ("Thaler analysis")**
*   **Definition**: A robust simulation technique. It generates "Random Noise" data and compares it to your real data.
*   **Rule**: If your Real Factor has a higher Eigenvalue than the Random Noise Factor, it is a **Real** discovery. If it's lower, it's just noise. This is the "Gold Standard" for deciding how many traits exist.

### **Factor Loadings**
*   **Definition**: The correlation between an *Item* and a *Factor*.
*   **Example**: If Question 5 has a loading of **0.75** on Factor 1, it is a "Strong Definition" of that Factor.
*   **Cross-Loading**: When a question loads strongly on *two* factors (e.g., Sattva AND Rajas). This is bad; items should correspond to only one trait.

---

## 4. Scoring Methodology (The Formula)

We calculate the final scores using a **Relative Percentage of Magnitude** approach to align with your original methodology.

### **Steps:**
1.  **Calculate Mean Scores**:
    *   Take the average response (1-7) for all items in a scale.
    *   $S_{mean} = \text{Average}(S_1, S_2, ... S_{27})$
    *   $R_{mean} = \text{Average}(R_1, R_2, ... R_{25})$
    *   $T_{mean} = \text{Average}(T_1, T_2, ... T_{27})$
    *   *Note: Using the Mean handles the different number of items (25 vs 27) fairly.*

2.  **Calculate Total Magnitude**:
    *   $Total = S_{mean} + R_{mean} + T_{mean}$

3.  **Normalize to Percentage**:
    *   $\text{Sattva \%} = (S_{mean} / Total) \times 100$
    *   $\text{Rajas \%} = (R_{mean} / Total) \times 100$
    *   $\text{Tamas \%} = (T_{mean} / Total) \times 100$

This ensures that $S + R + T = 100\%$ for every respondent.
