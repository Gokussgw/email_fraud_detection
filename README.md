# 🚨 Email Fraud Detection AI 🛡️

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.7+-orange.svg)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.51+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Spot the scam before it spots you!** 🤖✨

An intelligent machine learning system that detects fraudulent emails with **99% accuracy** using advanced NLP techniques. Built with Python, trained on real email data, and deployed as an interactive web app.

## 🔥 Features

- **Lightning-Fast Detection**: Instant analysis of email content
- **High Accuracy**: 99% precision on fraud detection
- **User-Friendly Web Interface**: No coding required - just paste and predict!
- **Advanced NLP**: TF-IDF vectorization with stopword filtering
- **Confidence Scores**: Know how sure the AI is about its prediction
- **Open Source**: Fully transparent and customizable

## 🎯 Demo

Try it live: [Email Fraud Detector Web App](http://localhost:8501) (when running locally)

![Demo Image](demo.png) <!-- Replace demo.png with your actual screenshot file --> <!-- Add a screenshot of your Streamlit app -->

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip package manager

### Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/yourusername/email-fraud-detection.git
   cd email-fraud-detection
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download the dataset**
   - Get the fraud email dataset from [Kaggle](https://www.kaggle.com/datasets/llabhishekll/fraud-email-dataset)
   - Save as `fraud_email_.csv` in the project root

5. **Train the model** (optional - pre-trained model included)
   ```bash
   python main.py
   # Or run the Jupyter notebook for interactive training
   jupyter notebook email_fraud_detection.ipynb
   ```

6. **Launch the web app**
   ```bash
   streamlit run app.py
   ```
   Open http://localhost:8501 in your browser!

## 📊 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 99% |
| Precision (Fraud) | 100% |
| Recall (Fraud) | 97% |
| F1-Score | 99% |

- **Confusion Matrix**: Perfect balance between catching fraud and avoiding false positives
- **Training Data**: 11,929 real emails (fraudulent & legitimate)
- **Algorithm**: Logistic Regression with TF-IDF features

## 🛠️ Tech Stack

- **Machine Learning**: Scikit-learn, NLTK
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Web App**: Streamlit
- **Serialization**: Joblib

## 📁 Project Structure

```
email-fraud-detection/
├── app.py                 # Streamlit web application
├── main.py               # Training script
├── email_fraud_detection.ipynb  # Interactive Jupyter notebook
├── fraud_email_model.pkl # Trained model (generated)
├── tfidf_vectorizer.pkl  # Text vectorizer (generated)
├── fraud_email_.csv      # Dataset (download from Kaggle)
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🎮 Usage Examples

### Web App
1. Paste any email text
2. Click "Check Email"
3. Get instant fraud analysis with confidence score!

### Python API
```python
from app import load_model, preprocess_text

model, vectorizer = load_model()
processed_text = preprocess_text("Your email content here")
prediction = model.predict(vectorizer.transform([processed_text]))
print("Fraud!" if prediction[0] == 1 else "Safe!")
```

## 🤝 Contributing

We love contributions! 🚀

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Ideas for contributions:
- Add more ML algorithms (SVM, Random Forest, Neural Networks)
- Improve text preprocessing (stemming, lemmatization)
- Add email header analysis
- Create a REST API
- Add model explainability features

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

## 🙏 Acknowledgments

- Dataset from [Kaggle Fraud Email Corpus](https://www.kaggle.com/datasets/llabhishekll/fraud-email-dataset)
- Inspired by real-world email security challenges
- Built with ❤️ for a safer digital world

---

**Star this repo** ⭐ if you found it helpful!

**Have questions?** Open an issue or reach out!

*Stay safe from email scams!* 🛡️📧
