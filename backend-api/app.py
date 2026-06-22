from flask import Flask, request, jsonify
import joblib
import re
import string

# Load models and vectorizer
vectorizer = joblib.load('models/tfidf_vectorizer.pkl')
LR = joblib.load('models/logistic_regression_model.pkl')
DT = joblib.load('models/decision_tree_model.pkl')
GB = joblib.load('models/gradient_boosting_model.pkl')
RF = joblib.load('models/random_forest_model.pkl')

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'\W', ' ', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = clean_text(data['text'])
    X = vectorizer.transform([text])
    
    # Get predictions from each model
    pred_LR = LR.predict(X)
    pred_DT = DT.predict(X)
    pred_GB = GB.predict(X)
    pred_RF = RF.predict(X)
    
    # Choose the majority prediction
    predictions = [pred_LR[0], pred_DT[0], pred_GB[0], pred_RF[0]]
    majority_vote = max(set(predictions), key=predictions.count)
    
    # Return prediction result
    return jsonify({"prediction": "Fake News" if majority_vote == 0 else "Not Fake News"})

if __name__ == '__main__':
    app.run(port=5000)
