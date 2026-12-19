
import joblib

MODEL_PATH = "mailguard_logreg_pipeline.joblib"

model = joblib.load(MODEL_PATH)


def classify_email(email_text):
    """
    Classify an email as SPAM or LEGITIMATE.

    Args:
        email_text (str): Email subject and body.

    Returns:
        dict: Prediction and estimated spam probability.
    """

    if not isinstance(email_text, str) or not email_text.strip():
        raise ValueError("Please provide a non-empty email.")

    prediction = model.predict([email_text])[0]
    probabilities = model.predict_proba([email_text])[0]

    spam_index = list(model.classes_).index(1)
    spam_score = float(probabilities[spam_index])

    label = "SPAM" if prediction == 1 else "LEGITIMATE"

    return {
        "prediction": label,
        "spam_score": round(spam_score, 4)
    }


if __name__ == "__main__":

    sample_email = """
    Congratulations! You have won a special prize.
    Click the link below to claim your reward immediately.
    """

    result = classify_email(sample_email)

    print("Prediction:", result["prediction"])
    print("Spam score:", result["spam_score"])
