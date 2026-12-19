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

The final model uses a Scikit-learn Pipeline consisting of two components.

### 1. Feature Extraction – TF-IDF

- Maximum features: 50,000
- N-gram range: Unigrams and bigrams (1, 2)
- Minimum document frequency: 2
- Maximum document frequency: 0.95
- Sublinear TF: Enabled
- Stop words: English

### 2. Classification – Logistic Regression

- Maximum iterations: 1,000
- Class weighting: Balanced
- Random state: 42

The TF-IDF vectorizer and Logistic Regression classifier are combined into a single Scikit-learn Pipeline.

## Dataset

The refined and deduplicated dataset contains **38,963 email records**.

- Input feature: `email_text`
- Target variable: `label`
- Label 0: Legitimate
- Label 1: Spam

The dataset was cleaned and preprocessed before model training. Exact duplicate email texts were removed.

The original dataset is not included in this repository.

### Obtaining the Dataset

The project uses the `CEAS_08.csv` file from the following Kaggle dataset:

[Phishing Email Dataset – Kaggle](https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset)

To reproduce the notebook:

1. Download the dataset from Kaggle.
2. Locate the `CEAS_08.csv` file.
3. Place it in the location expected by the notebook, or update the dataset file path in the notebook accordingly.
4. Run the notebook cells in sequence.

## Model Evaluation

The final Logistic Regression model was evaluated using five-fold Stratified Group Cross-Validation, grouping records by sender identity.

| Metric | Mean Score |
|:---:|:---:|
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

The trained model artifact is hosted separately on Hugging Face.

## Installation

Clone the repository:

```bash
git clone https://github.com/Basir58/MailGuard-AI.git
cd MailGuard-AI
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Model Usage

The repository includes a reusable inference function named `classify_email()` in `inference.py`.

First, download the trained model file, `mailguard_logreg_pipeline.joblib`, from the Hugging Face model repository and place it in the same directory as `inference.py`.

Then use the following code:

```python
from inference import classify_email

email = """
Congratulations! You have won a special prize.
Click the link below to claim your reward.
"""

result = classify_email(email)

print("Prediction:", result["prediction"])
print("Spam score:", result["spam_score"])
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
- Performance on unseen datasets may differ from the reported validation results.
- Spam scores are estimated probabilities and are not necessarily calibrated.
- The model should not be treated as a standalone email security solution.
- Spam patterns and email language evolve over time, which may affect model performance.

## Future Improvements

- Evaluate the model on independent external email datasets.
- Incorporate additional email metadata and URL-based features.
- Explore transformer-based email classification models.
- Develop an interactive web-based email classification interface.

## Dataset Attribution and License

This project uses the `CEAS_08.csv` file obtained from the [Phishing Email Dataset on Kaggle](https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset), whose Kaggle dataset page identifies the license as **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**.

The original dataset collection is also associated with the following publication:

Champa, A. I., Rabbi, M. F., & Zibran, M. F. (2023). *Phishing Email Curated Datasets*. Zenodo. https://doi.org/10.5281/zenodo.8339691

### Modifications Made

The original dataset was cleaned and preprocessed for this project. Modifications included:

- Handling missing values.
- Combining email subjects and bodies into a single text feature.
- Normalizing email text.
- Removing duplicate email records.
- Extracting TF-IDF features.
- Training and evaluating machine learning classification models.

Neither the original nor the processed CSV dataset is redistributed in this repository.

**Dataset License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

**Original Dataset Source:** [Naser Abdullah Alam – Phishing Email Dataset on Kaggle](https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset).

The trained model artifact hosted on Hugging Face is distributed under CC BY-SA 4.0 as a conservative ShareAlike approach to the use of the licensed training material. This is not a legal determination that every machine learning model trained on CC BY-SA material necessarily constitutes an adaptation.

This project is an independent implementation and does not imply endorsement by the original dataset creator or contributors.

---

**Project:** MailGuard AI – Email Spam Classification

**GitHub:** [MailGuard AI](https://github.com/Basir58/MailGuard-AI)

**Kaggle Notebook:** [MailGuard AI – Email Spam Classification](https://www.kaggle.com/code/basir58/mailguard-ai-email-spam-classification)

**Hugging Face Model:** [MailGuard AI – Email Spam Classifier](https://huggingface.co/Basir58/mailguard-ai-email-spam-classifier)
