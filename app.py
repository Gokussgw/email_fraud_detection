import streamlit as st
import joblib
import nltk
from nltk.corpus import stopwords

# Load the trained model and vectorizer
@st.cache_resource
def load_model():
    model = joblib.load('fraud_email_model.pkl')
    vectorizer = joblib.load('tfidf_vectorizer.pkl')
    return model, vectorizer

model, vectorizer = load_model()

# Download stopwords if needed
nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    if not isinstance(text, str):
        return ''
    text = text.lower()
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return ' '.join(words)

# Streamlit app
st.title("Email Fraud Detection")
st.write("Enter an email text below to check if it's fraudulent or legitimate.")

email_text = st.text_area("Email Text", height=200)

if st.button("Check Email"):
    if email_text.strip():
        # Preprocess
        processed = preprocess_text(email_text)

        # Vectorize
        X = vectorizer.transform([processed])

        # Predict
        prediction = model.predict(X)[0]
        probability = model.predict_proba(X)[0]

        if prediction == 1:
            st.error(f"🚨 Fraudulent Email Detected!\n\nConfidence: {probability[1]*100:.2f}%")
        else:
            st.success(f"✅ Legitimate Email\n\nConfidence: {probability[0]*100:.2f}%")
    else:
        st.warning("Please enter some email text.")