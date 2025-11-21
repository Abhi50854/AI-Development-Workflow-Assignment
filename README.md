# **Assignment: Understanding the AI Development Workflow**

**Course:** AI for Software Engineering
**Duration:** 7 Days
**Total Points:** 100

---

# **Part 1: Short Answer Questions (30 points)**

## **1. Problem Definition (6 points)**

### **Hypothetical AI Problem**

Predicting employee resignation within the next 60 days.

### **Objectives**

1. Identify high-risk employees early to allow timely intervention.
2. Reduce employee turnover costs.
3. Improve HR decision-making through data-driven insights.

### **Stakeholders**

* **HR Department**
* **Company Management / Executives**

### **KPI**

* **Model Accuracy or F1-Score** to measure how well the system identifies employees likely to resign.

---

## **2. Data Collection & Preprocessing (8 points)**

### **Data Sources**

1. Human Resource Information System (HRIS) records.
2. Employee survey results and job satisfaction assessments.

### **Potential Bias**

* Survey responses may be biased if only certain employee groups respond regularly, leading to skewed results that underrepresent disengaged employees.

### **Preprocessing Steps**

1. Handle missing values (e.g., imputation).
2. Normalize numeric features like salary or tenure.
3. Encode categorical features such as job role or department.

---

## **3. Model Development (8 points)**

### **Chosen Model**

**Random Forest Classifier**, because:

* It handles both categorical and numerical data well.
* It is robust to overfitting and works well with structured business datasets.

### **Data Split**

* **70% Training**, **15% Validation**, **15% Testing**

### **Hyperparameters to Tune**

1. **Number of Trees (n_estimators):** Too few reduces learning ability; too many increases computation cost.
2. **Maximum Depth:** Controls model complexity and helps prevent overfitting.

---

## **4. Evaluation & Deployment (8 points)**

### **Evaluation Metrics**

1. **Precision:** Ensures employees predicted as "likely to resign" are correct, reducing unnecessary HR interventions.
2. **Recall:** Ensures the model catches most employees who truly intend to resign.

### **Concept Drift**

Concept drift occurs when data patterns change over time, reducing model performance.
**Monitoring method:** Track weekly model accuracy and trigger retraining if performance drops below a threshold.

### **Technical Deployment Challenge**

* **Scalability:** Real-time predictions for thousands of employees may require high compute resources and efficient load balancing.

---

# **Part 2: Case Study Application (40 points)**

## **Scenario**

A hospital wants an AI system to predict patient readmission within 30 days of being discharged.

---

## **A. Problem Scope (5 points)**

### **Problem Definition**

Predict whether a patient is likely to be readmitted within 30 days after hospital discharge.

### **Objectives**

1. Reduce preventable readmissions.
2. Prioritize high-risk patients for follow-up care.
3. Improve hospital operational efficiency and patient outcomes.

### **Stakeholders**

* Hospital administration
* Physicians and medical staff
* Patients
* Health insurance providers

---

## **B. Data Strategy (10 points)**

### **Data Sources**

1. Electronic Health Records (EHRs) including diagnosis, treatment plans, lab results.
2. Patient demographics and social attributes (age, gender, location).

### **Ethical Concerns**

1. **Patient Privacy:** Sensitive medical information must be securely stored and anonymized.
2. **Bias in Data:** Underserved demographic groups may be underrepresented, causing unfair predictions.

### **Preprocessing Pipeline**

1. **Data Cleaning**

   * Remove duplicate entries.
   * Fill missing lab or demographic values.

2. **Feature Engineering**

   * Calculate number of previous readmissions.
   * Create features like average treatment duration or number of chronic conditions.

3. **Encoding & Scaling**

   * Encode categorical fields (e.g., discharge type).
   * Normalize numeric values like lab results and age.

---

## **C. Model Development (10 points)**

### **Chosen Model**

**Gradient Boosting Classifier** (e.g., XGBoost or LightGBM) because:

* Handles medical tabular data well.
* Provides high predictive accuracy and feature importance.

### **Hypothetical Confusion Matrix**

|                   | Predicted Readmit | Predicted No Readmit |
| ----------------- | ----------------- | -------------------- |
| Actual Readmit    | 60 (TP)           | 20 (FN)              |
| Actual No Readmit | 30 (FP)           | 90 (TN)              |

### **Precision & Recall**

* **Precision:**
  TP / (TP + FP) = 60 / (60 + 30) = **0.67**

* **Recall:**
  TP / (TP + FN) = 60 / (60 + 20) = **0.75**

---

## **D. Deployment (10 points)**

### **Deployment Steps**

1. Export the trained model as a service (e.g., REST API).
2. Integrate with hospital EHR systems.
3. Set up scheduled batch scoring after patient discharge.
4. Display risk scores in dashboards used by doctors and nurses.
5. Monitor model performance over time.

### **Regulation Compliance**

To comply with healthcare regulations such as HIPAA:

* Encrypt patient data in transit and at rest.
* Use role-based access control.
* Maintain audit logs for all data access.
* Anonymize identifiable data where possible.

---

## **E. Optimization (5 points)**

### **Reducing Overfitting**

* Apply **cross-validation (K-fold)** to ensure the model generalizes well to unseen patient data.

---

# **Part 3: Critical Thinking (20 points)**

## **A. Ethics & Bias (10 points)**

### **Impact of Biased Training Data**

If historical data underrepresents certain communities (e.g., rural patients or minority groups), the model may:

* Assign lower risk scores to patients who actually need support.
* Lead to unfair care distribution and worse health outcomes.

### **Mitigation Strategy**

* Apply **fairness-aware rebalancing techniques**, such as reweighting or oversampling underrepresented patient groups.

---

## **B. Trade-offs (10 points)**

### **Interpretability vs Accuracy**

* Highly accurate models like Gradient Boosting or Neural Networks may be harder for clinicians to interpret.
* More interpretable models (e.g., Logistic Regression or Decision Trees) offer transparency but may perform slightly worse.

### **Limited Computational Resources**

If the hospital has limited compute power:

* Lightweight models like Logistic Regression or Random Forest may be better than deep learning due to lower processing time and memory usage.

---

# **Part 4: Reflection & Workflow Diagram (10 points)**

## **Reflection (5 points)**

### **Most Challenging Part**

The biggest challenge was designing a preprocessing pipeline that balanced medical complexity, missing data, and privacy requirements.

### **How to Improve with More Resources**

With additional time:

* Collect more historical patient data.
* Conduct real-world testing with doctors to refine interpretability.
* Implement automated model retraining and monitoring.

---

## **Workflow Diagram (5 points)**

**AI Development Workflow (Flowchart)**

```
Problem Definition
        ↓
Data Collection
        ↓
Data Cleaning & Preprocessing
        ↓
Feature Engineering
        ↓
Model Selection & Training
        ↓
Evaluation & Metrics
        ↓
Deployment
        ↓
Monitoring & Maintenance
```

---

# **End of Assignment**