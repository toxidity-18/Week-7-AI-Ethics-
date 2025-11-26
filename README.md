
# AI Ethics Assignment
**Theme:** Designing Responsible and Fair AI Systems 🌍⚖️  

This repository contains the complete submission for the AI Ethics assignment, including theoretical analysis, case study solutions, practical audits, ethical reflection, and a bonus policy task.

---

## **Project Structure**

```

AI_Ethics_Assignment/
├── data/                 # Datasets
│   └── compas-scores-two-years.csv
├── figures/              # Visualizations from Part 3
├── notebooks/            # Optional Jupyter notebooks
│   └── Part3_COMPAS_Fairness_Audit.ipynb
├── reports/              # PDF submissions
│   ├── Part1_Theoretical_Understanding.pdf
│   ├── Part2_Case_Study_Analysis.pdf
│   ├── Part3_Report.pdf
│   ├── Part4_Ethical_Reflection.pdf
│   └── Bonus_Ethical_AI_Healthcare.pdf
├── src/                  # Python scripts
│   └── part3_compas_audit.py
└── README.md

````

---

## **Part 1: Theoretical Understanding**
- Short answer questions on algorithmic bias, transparency, explainability, and GDPR.
- Ethical principles matching.
- File: `reports/Part1_Theoretical_Understanding.pdf`

---

## **Part 2: Case Study Analysis**
- Case 1: Biased Hiring Tool (Amazon AI recruiting)
- Case 2: Facial Recognition in Policing
- File: `reports/Part2_Case_Study_Analysis.pdf`

---

## **Part 3: Practical Audit (COMPAS Dataset)**
- Bias audit using AI Fairness 360.
- Metrics: Disparate Impact, Equal Opportunity Difference, False Positive Rate Difference.
- Bias mitigation: Reweighing.
- Files:
  - `src/part3_compas_audit.py` – Python script
  - `notebooks/Part3_COMPAS_Fairness_Audit.ipynb` – Jupyter notebook (optional)
  - `figures/fairness_metrics.png` – Visualization
  - `reports/Part3_Report.pdf` – 300-word findings report

### **Run Instructions**
1. Install dependencies:

```bash
pip install pandas numpy matplotlib scikit-learn aif360
````

2. Ensure COMPAS dataset is in `data/compas-scores-two-years.csv`.
3. Create folder for figures:

```bash
mkdir figures
```

4. Run the Python audit script:

```bash
python src/part3_compas_audit.py
```

5. Metrics will display in the terminal, and the bar chart will save to `figures/fairness_metrics.png`.

---

## **Part 4: Ethical Reflection**

* Reflection on applying ethical AI principles in personal projects.
* File: `reports/Part4_Ethical_Reflection.pdf`

---

## **Bonus Task: Ethical AI Policy (Healthcare)**

* Guidelines for consent, bias mitigation, transparency, accountability, and data privacy.
* File: `reports/Bonus_Ethical_AI_Healthcare.pdf`

---

## **Tools & Libraries**

* **Python 3.8+**
* Libraries: `pandas`, `numpy`, `matplotlib`, `scikit-learn`, `aif360`
* Optional: `seaborn` for enhanced plots

---

## **Notes**

* Ensure all numeric encoding for categorical columns before using AI Fairness 360.
* Follow the FAIR principles and responsible AI guidelines when extending this project.
