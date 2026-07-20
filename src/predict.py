import joblib

# Load the saved model and vectorizer
model = joblib.load("../models/phishing_email_model.pkl")
vectorizer = joblib.load("../models/tfidf_vectorizer.pkl")


def predict_email(email_text):
    # Convert the email into TF-IDF features
    email_vector = vectorizer.transform([email_text])

    # Predict
    prediction = model.predict(email_vector)

    if prediction[0] == 1:
        return "🚨 Phishing Email"
    else:
        return "✅ Safe Email"


if __name__ == "__main__":

    print("=" * 50)
    print(" AI-Driven Phishing Email Detection ")
    print("=" * 50)

    email = input("\nEnter Email Text:\n\n")

    result = predict_email(email)

    print("\nPrediction:", result)