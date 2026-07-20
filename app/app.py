import streamlit as st
import joblib
import re
import string
import nltk
from pathlib import Path

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# ----------------------------------------------------
# Download NLTK resources (only if not available)
# ----------------------------------------------------
try:
    stopwords.words("english")
except LookupError:
    nltk.download("stopwords")

try:
    nltk.data.find("corpora/wordnet")
except LookupError:
    nltk.download("wordnet")

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------
st.set_page_config(
    page_title="AI Phishing Email Detection",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ----------------------------------------------------
# Custom CSS
# ----------------------------------------------------
st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

.block-container{
    padding-top:4rem;
    padding-bottom:2rem;
}

.title{
    font-size:48px;
    font-weight:bold;
    color:#4CAF50;
    text-align:center;
    margin-top:30px;
    margin-bottom:15px;
}

.subtitle{
    font-size:18px;
    color:#C9D1D9;
    text-align:center;
    margin-bottom:25px;
}

.stButton>button{
    width:100%;
    background:#4CAF50;
    color:white;
    border-radius:10px;
    height:50px;
    font-size:18px;
    font-weight:bold;
    border:none;
}

.stButton>button:hover{
    background:#2E7D32;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------
st.sidebar.title("🛡️ About Project")

st.sidebar.info(
"""
### AI-Driven Phishing Email Detection

This project detects phishing emails using:

- NLP
- TF-IDF
- Machine Learning
- Neural Network
- Streamlit

**Best Model Accuracy:** 96.35%
"""
)

st.sidebar.markdown("---")

st.sidebar.success("IICT AI & ML Internship Project")

# ----------------------------------------------------
# Load Model
# ----------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

model = joblib.load(MODEL_DIR / "phishing_email_model.pkl")
vectorizer = joblib.load(MODEL_DIR / "tfidf_vectorizer.pkl")

# ----------------------------------------------------
# Text Cleaning Function
# ----------------------------------------------------
def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S+|www\S+|https\S+", "", text)

    text = re.sub(r"<.*?>", "", text)

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    text = re.sub(r"\d+", "", text)

    text = re.sub(r"\s+", " ", text).strip()

    words = text.split()

    words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)

# ----------------------------------------------------
# Header
# ----------------------------------------------------
st.markdown("""
<h1 style='text-align:center;
color:#4CAF50;
margin-top:25px;
margin-bottom:10px;
font-size:48px;'>

🛡️ AI-Driven Phishing Email Detection

</h1>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="subtitle">Detect phishing emails using Natural Language Processing (NLP) and Machine Learning.</p>',
    unsafe_allow_html=True
)

# ----------------------------------------------------
# Text Area
# ----------------------------------------------------
email = st.text_area(
    "📧 Paste Email Content",
    height=250,
    placeholder="Paste the complete email here..."
)

# ----------------------------------------------------
# Prediction
# ----------------------------------------------------
if st.button("🔍 Predict Email"):

    if email.strip() == "":

        st.warning("Please enter an email.")

    else:

        cleaned_email = clean_text(email)

        email_vector = vectorizer.transform([cleaned_email])

        prediction = model.predict(email_vector)[0]

        probability = model.predict_proba(email_vector)

        confidence = probability.max() * 100

        st.markdown("---")

        if prediction == 1:

            st.error("🚨 **Phishing Email Detected**")

        else:

            st.success("✅ **Safe Email**")

        st.info(f"Prediction Confidence: **{confidence:.2f}%**")

# ----------------------------------------------------
# Footer
# ----------------------------------------------------
st.markdown("---")

st.markdown(
"""
<div class="footer">

Developed by <b>VIJAY SAI GUNA PAGOTI</b><br>

IICT AI & ML Internship Project

</div>
""",
unsafe_allow_html=True)