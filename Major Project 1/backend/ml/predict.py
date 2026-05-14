import os
import pickle
from ml.train_model import text_cleaning

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'ml', 'fake_news_model.pkl')
VECTORIZER_PATH = os.path.join(BASE_DIR, 'ml', 'vectorizer.pkl')

def load_artifacts():
    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        raise FileNotFoundError("Model or Vectorizer not found. Please run train_model.py first.")
        
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    with open(VECTORIZER_PATH, 'rb') as f:
        vectorizer = pickle.load(f)
        
    return model, vectorizer

def predict_news(text):
    model, vectorizer = load_artifacts()
    
    # 1. Preprocess the text
    cleaned_text = text_cleaning(text)
    
    # 2. Vectorize
    vectorized_text = vectorizer.transform([cleaned_text])
    
    # 3. Predict
    prediction = model.predict(vectorized_text)
    probabilities = model.predict_proba(vectorized_text)
    
    # 0 = Fake, 1 = Real
    result = "Real" if prediction[0] == 1 else "Fake"
    
    # Get confidence
    confidence = probabilities[0][prediction[0]]
    
    return {
        "prediction": result,
        "confidence": round(confidence * 100, 2)
    }
