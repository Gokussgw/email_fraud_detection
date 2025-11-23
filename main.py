import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import nltk
from nltk.corpus import stopwords
import joblib

# Download stopwords if not already
nltk.download('stopwords')

# Load the dataset
# Download the dataset from https://www.kaggle.com/datasets/llabhishekll/fraud-email-dataset
# Save it as 'fraud_email_.csv' in the project directory
df = pd.read_csv('fraud_email_.csv')

# Assuming columns are 'Text' and 'Class' (adjust if different)
print("Dataset shape:", df.shape)
print("Columns:", df.columns)
print(df.head())

# Preprocessing
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    # Simple preprocessing: lower case, remove stop words
    if not isinstance(text, str):
        return ''
    text = text.lower()
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return ' '.join(words)

df['processed_text'] = df['Text'].apply(preprocess_text)

# Vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(df['processed_text'])
y = df['Class']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluation
print("Classification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(8,6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

# Save the model and vectorizer
joblib.dump(model, 'fraud_email_model.pkl')
joblib.dump(vectorizer, 'tfidf_vectorizer.pkl')
print("Model and vectorizer saved.")