# 🛡️ AI-Driven Phishing Email Detection

An intelligent Machine Learning application that detects whether an email is **Safe** or **Phishing** using **Natural Language Processing (NLP)** and **Machine Learning**. The project includes a trained ML model, a command-line prediction script, and a user-friendly Streamlit web application.

---

## 📌 Project Overview

Phishing emails are one of the most common cyber threats used to steal sensitive information such as passwords, banking details, and personal data.

This project uses **Natural Language Processing (NLP)** and **Machine Learning** to classify emails as:

- ✅ Safe Email
- 🚨 Phishing Email

The application preprocesses email text, converts it into numerical features using **TF-IDF Vectorization**, and predicts the email category using a trained Machine Learning model.

---

## 🚀 Features

- Email text classification
- NLP-based text preprocessing
- TF-IDF Feature Extraction
- Multiple Machine Learning models
- Model performance comparison
- Command-line prediction (`predict.py`)
- Interactive Streamlit Web Application
- Professional project structure

---

## 🛠️ Technologies Used

### Programming Language
- Python 3

### Libraries
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Joblib
- Matplotlib
- Seaborn
- Streamlit

### Machine Learning Models
- Logistic Regression
- Naive Bayes
- Random Forest
- Neural Network (MLPClassifier)

---

## 📂 Project Structure

```text
AI_Phishing_Email_Detection
│
├── app
│   └── app.py
│
├── data
│   └── Phishing_Email.csv
│
├── images
│   └── model_accuracy.png
│
├── models
│   ├── phishing_email_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebook
│   └── phishing_email_detection.ipynb
│
├── src
│   └── predict.py
│
├── README.md
├── requirements.txt
├── .gitignore
└── venv
```

---

## 📊 Dataset

Dataset contains labeled email messages.

### Classes

- Safe Email
- Phishing Email

The dataset was cleaned and preprocessed before training the Machine Learning models.

---

## 🔄 NLP Preprocessing

The following preprocessing steps were applied:

- Convert text to lowercase
- Remove URLs
- Remove HTML tags
- Remove punctuation
- Remove numbers
- Remove stopwords
- Lemmatization
- TF-IDF Vectorization

---

## 🤖 Machine Learning Models

The following algorithms were trained and evaluated:

| Model | Accuracy |
|--------|---------:|
| Logistic Regression | 95.98% |
| Naive Bayes | 95.04% |
| Random Forest | 95.92% |
| Neural Network (MLP) | **96.35%** |

The **Neural Network (MLPClassifier)** achieved the highest accuracy and was selected as the final model.

---

## 📈 Model Performance

The trained model achieved:

- Accuracy: **96.35%**
- High Precision
- High Recall
- High F1-Score

The confusion matrix and model comparison were generated during evaluation.

---

## 💻 Streamlit Web Application

The project includes a Streamlit application where users can:

- Paste email content
- Click **Predict**
- Instantly identify whether the email is Safe or Phishing

Run the application using:

```bash
cd app
streamlit run app.py
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/itsmevijay005/AI-Driven-Phishing-Email-Detection.git
```

Move into the project folder:

```bash
cd AI-Driven-Phishing-Email-Detection
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Command-Line Prediction

```bash
cd src
python predict.py
```

---

## 📷 Screenshots

### Streamlit Home Page

_Add your application screenshot here._

### Safe Email Prediction

_Add screenshot here._

### Phishing Email Prediction

_Add screenshot here._

---

## 🎯 Future Improvements

- Deep Learning (LSTM / Transformer Models)
- Explainable AI (SHAP/LIME)
- Email URL Analysis
- Real-time Email Scanner
- Browser Extension
- Cloud Deployment
- API Integration

---

## 👨‍💻 Developed By

**Vijay**

B.Tech – Computer Science & Engineering

AI & Machine Learning Enthusiast

---

## 📜 License

This project is developed for educational and internship purposes.