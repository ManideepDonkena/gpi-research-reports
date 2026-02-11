# Student-Specific Assessment & Big Five Comparison Implementation Plan

Create a dedicated student-focused assessment interface (`student-assessment/`) distinct from the stealth prototype. This version prioritizes **Student-Tailored Guna Items** (Likert) and **Big Five Personality Items** (Likert) to enable comparative validation.

## 1. Web Interface Structure (`student-assessment/`)

Clone the stealth assessment structure but modify the content flow:

- **Demographics**: Add GPA, Major, Year of Study.
- **Section 1: Guna Assessment (Student-Tailored)**:
  - 15-20 Likert scale items per Guna (Sattva, Rajas, Tamas)
  - Use "Student-tailored item bank" provided in prompt
- **Section 2: Big Five Assessment (BFI-10)**:
  - 10-item short form for Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness
- **Section 3: Stealth Scenarios (Optional Supplement)**:
  - 3-5 high-discrimination scenarios from the stealth prototype (reused code)
- **Results Page**:
  - Show Guna Profile + Big Five Profile
  - Download Session JSON

### New: Behavioral Metadata Tracking
The web interface will capturing the following implicit signals per section:
- **Time Taken (ms)**: Total time spent on the section.
- **Cursor Distance (px)**: Total pixel distance traveled by the mouse.
- **Answer Changes**: Number of times a user changes their selection before submitting.

## 2. Hypothesis Definition & Analysis Plan

We will test the following relationships between the systems:

| Guna (Ancient) | Big Five (Modern) Hypothesis | Rationale |
|---|---|---|
| **Sattva** (Harmony/Clarity) | (+) Conscientiousness | Discipline, duty, orderliness |
| **Sattva** | (+) Agreeableness | Compassion, non-violence, trust |
| **Sattva** | (+) Openness | Interest in wisdom/learning (Jnana) |
| **Rajas** (Passion/Activity) | (+) Extraversion | Energy, social dominance, activity |
| **Rajas** | (+) Neuroticism | Anxiety, comparison, distress over failure |
| **Tamas** (Inertia/Dullness) | (-) Conscientiousness | Laziness, negligence, procrastination |
| **Tamas** | (-) Openness | Lack of interest in learning, rigidity |
| **Tamas** | (+) Neuroticism | Depression, fear, helplessness |

### Behavioral Hypotheses (Exploratory)
- **Rajas**: Correlates with **High Cursor Distance** (restlessness) & **Fast Time** (impulsivity).
- **Tamas**: Correlates with **Slow Time** (lethargy/indecision) & **Low Answer Changes** (passive).
- **Sattva**: Correlates with **Moderate Time** (deliberation) & **Low Answer Changes** (clarity).

## 3. Dummy Data & Analysis Python Scripts

- **`generate_student_data.py`**:
  - Generate 300 student profiles
  - Create correlations: When S is high, C & A are high; when R is high, E & N are high.
  - **New**: Simulate behavioral metadata correlated with Gunas (e.g., Rajas = high movement).
- **`comparative_analysis.py`**:
  - Load session JSONs
  - Calculate Guna Scores (Mean of Likert items)
  - Calculate Big Five Scores (BFI-10 scoring logic)
  - Run correlation matrix (Pearson/Spearman)
  - **New**: Correlate Behavioral Metadata vs Guna Scores.
  - Generate Heatmap Visualization

## 4. Verification

- **Browser**: Verify new survey flow (Demographics -> Guna Likert -> Big Five -> Scenarios -> Results)
- **Data**: Verify exported JSON contains both Guna and Big Five responses
- **Analysis**: Verify python script detects the programmed correlations in dummy data
