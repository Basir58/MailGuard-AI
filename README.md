# MailGuard AI – Email Spam Classification

## Overview

MailGuard AI is a machine learning-based email classification system that identifies whether an email is **SPAM** or **LEGITIMATE**.

The project uses TF-IDF feature extraction and Logistic Regression to build a lightweight and reusable email classification pipeline.

## Project Objectives

- Explore and preprocess an email dataset.
- Build a refined dataset suitable for machine learning.
- Experiment with multiple classification algorithms.
- Evaluate model performance using sender-grouped validation.
- Train and release a reusable machine learning model.

## Model Architecture

The final model uses a Scikit-learn Pipeline consisting of:

**1. Feature Extraction – TF-IDF**
- Maximum features: 50,000
- N-gram range: Unigrams and bigrams
- Minimum document frequency: 2
- Maximum document frequency: 0.95
- Sublinear TF: Enabled
- Stop words: English

**2. Classification – Logistic Regression**
- Maximum iterations: 1,000
- Class weighting: Balanced
- Random state: 42

## Dataset

The refined and deduplicated dataset contains 38,963 email records.

- Input feature: `email_text`
- Target variable: `label`
- Label 0: Legitimate
- Label 1: Spam

The original dataset documentation should be consulted for label definitions, attribution and licensing conditions.

## Model Evaluation

The final Logistic Regression model was evaluated using five-fold Stratified Group Cross-Validation, grouping records by sender.

| Metric | Mean Score |
|---|---:|
| Accuracy | 99.42% |
| Precision | 99.56% |
| Recall | 99.38% |
| F1-score | 99.47% |
| ROC-AUC | 99.94% |

These are internal validation results on the same underlying dataset. Independent external dataset evaluation has not yet been conducted.

## Repository Structure

```text
MailGuard-AI/
│
├── mailguard_ai.ipynb
├── inference.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Model Usage

The repository includes an inference function named `classify_email()`.

After downloading the trained model from Hugging Face and placing it alongside `inference.py`, use:

```python
from inference import classify_email

email = """
Congratulations! You have won a special prize.
Click the link below to claim your reward.
"""

result = classify_email(email)

print(result)
```

Example output:

```python
{
    "prediction": "SPAM",
    "spam_score": 0.6337
}
```

The example output is illustrative; actual predictions and scores depend on the input email.

## Model Repository

The trained model and inference artifacts are hosted on Hugging Face:

[MailGuard AI – Hugging Face Model Repository](https://huggingface.co/Basir58/mailguard-ai-email-spam-classifier)

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Joblib
- Kaggle
- Hugging Face

## Limitations

- The model is designed for email spam classification, not specifically verified phishing detection.
- Performance on unseen datasets may differ.
- Spam scores are estimated probabilities and are not necessarily calibrated.
- The model should not be treated as a standalone email security solution.

## Future Improvements

- Evaluate the model on independent external datasets.
- Incorporate additional email metadata and URL-based features.
- Explore transformer-based classification models.
- Develop an interactive web-based classification interface.

---

**Project:** MailGuard AI – Email Spam Classification
