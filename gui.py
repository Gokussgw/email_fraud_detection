import tkinter as tk
from tkinter import messagebox
import joblib
import nltk
from nltk.corpus import stopwords

# Load the trained model and vectorizer
model = joblib.load('fraud_email_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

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

def predict_email():
    email_text = text_entry.get("1.0", tk.END).strip()
    if not email_text:
        messagebox.showwarning("Input Error", "Please enter an email text.")
        return

    # Preprocess
    processed = preprocess_text(email_text)

    # Vectorize
    X = vectorizer.transform([processed])

    # Predict
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0]

    if prediction == 1:
        result = f"Fraudulent Email\nConfidence: {probability[1]*100:.2f}%"
        messagebox.showerror("Prediction Result", result)
    else:
        result = f"Legitimate Email\nConfidence: {probability[0]*100:.2f}%"
        messagebox.showinfo("Prediction Result", result)

# Create GUI
root = tk.Tk()
root.title("Email Fraud Detection")
root.geometry("600x400")

# Label
label = tk.Label(root, text="Enter Email Text:", font=("Arial", 12))
label.pack(pady=10)

# Text entry
text_entry = tk.Text(root, height=10, width=70)
text_entry.pack(pady=10)

# Button
predict_button = tk.Button(root, text="Check for Fraud", command=predict_email, font=("Arial", 12))
predict_button.pack(pady=10)

# Run the GUI
root.mainloop()