# Task 07 – Pay-per-Application Flow (Matching Tune)

## Overview

This project implements an AI-powered Pay-per-Application matching system that ranks students against available job opportunities. The system starts with a baseline skill-overlap approach and improves it using a weighted matching strategy based on skills, experience, and education.

The project demonstrates an end-to-end AI matching workflow including data loading, ranking, evaluation, explainable recommendations, model persistence, and live verification.

---

## Objectives

- Build a baseline job matching system
- Improve ranking using weighted matching
- Generate explainable match recommendations
- Evaluate matching quality using standard metrics
- Save and reload the trained matching model
- Demonstrate an end-to-end matching workflow
- Handle common failures and edge cases

---

## Features

- Real-shaped student and job datasets
- Baseline Skill Matching
- Tuned Weighted Matching
- Explainable AI Recommendations
- Student Ranking
- Model Persistence using Joblib
- Live Demo
- Performance Evaluation
- Failure Handling
- Dependency Documentation

---

## Tech Stack

- Python 3.9+
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib

---

## Project Structure

```
Task_07_Pay_Per_Application_Flow/
│
├── data/
│   ├── students.csv
│   └── jobs.csv
│
├── models/
│   └── matching_model.pkl
│
├── outputs/
│   ├── baseline_matches.csv
│   ├── tuned_matches.csv
│   ├── evaluation_metrics.txt
│   ├── dependency_report.txt
│   ├── baseline_vs_tuned.txt
│   ├── experiment_log.txt
│   ├── demo_result.txt
│   ├── confusion_matrix.png
│   └── precision_recall_curve.png
│
├── src/
│   ├── __init__.py
│   ├── matching.py
│   ├── evaluation.py
│   └── model.py
│
├── train.py
├── app.py
├── requirements.txt
├── README.md
└── Task07_Pay_Per_Application_Flow.ipynb
```

---

## Dataset

### Student Dataset

Contains:

- Student ID
- Name
- Skills
- Experience
- CGPA
- Education

### Job Dataset

Contains:

- Job ID
- Company
- Job Role
- Required Skills
- Minimum Experience
- Required Education
- Expected Students (Ground Truth)

---

## Matching Strategy

### Baseline Matching

The baseline model ranks students based only on overlapping skills.

### Tuned Matching

The tuned model uses weighted scoring.

| Feature | Weight |
|----------|---------|
| Skills | 70% |
| Experience | 20% |
| Education | 10% |

Final Score:

```
Match Score = Skill Score + Experience Score + Education Score
```

---

## Explainable Matching

Each recommendation includes:

- Matched Skills
- Experience Validation
- Education Validation
- Final Match Score

Example:

```
Matched Skills:
Python
SQL
Git

Experience Requirement:
Satisfied

Education:
Matched
```

---

## Model Evaluation

The matching system is evaluated using:

- Accuracy
- Precision
- Recall
- False Positive Rate (FPR)

Current Results

| Metric | Value |
|---------|--------|
| Accuracy | 0.8625 |
| Precision | 1.0000 |
| Recall | 0.3529 |
| False Positive Rate | 0.0000 |

---

## Generated Outputs

The project automatically generates:

- Baseline Matching Results
- Tuned Matching Results
- Evaluation Metrics
- Confusion Matrix
- Precision-Recall Curve
- Dependency Report
- Experiment Log
- Baseline vs Tuned Comparison
- Demo Result
- Saved Matching Model

---

## Model Persistence

The trained matching model is stored using Joblib.

```
models/matching_model.pkl
```

The model can be reloaded without retraining.

---

## Failure Handling

Implemented checks include:

- Missing dataset files
- Empty datasets
- Missing columns
- Invalid input values
- Unexpected runtime exceptions
- Model loading validation

---

## Live Demo

Run the application:

```bash
python app.py
```

Train and evaluate:

```bash
python train.py
```

---

## Results

The tuned matching model provides:

- Better ranking quality
- Explainable recommendations
- Improved matching accuracy
- Real evaluation metrics
- End-to-end workflow

---

## Future Improvements

- Learning-to-Rank Models
- Semantic Matching using Embeddings
- Vector Database Integration
- Resume Parsing
- LLM-based Recommendation Engine
- MLflow Experiment Tracking
- REST API Deployment

---

## Author

**Amar Jaiswal**

B.Tech Computer Engineering

AI/ML Engineer Assessment – Task 07

---

## License

This project is developed for educational and assessment purposes.