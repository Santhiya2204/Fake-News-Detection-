from flask import Flask, render_template, request
import joblib
import string
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download('stopwords')

app = Flask(__name__)

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

stemmer = PorterStemmer()

stop_words = set(stopwords.words('english'))

def preprocess(text):

    text = text.lower()

    text = text.translate(str.maketrans('', '', string.punctuation))

    words = text.split()

    words = [
        stemmer.stem(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)


@app.route('/')

def home():

    return render_template("index.html")


@app.route('/predict', methods=['POST'])

def predict():

    news = request.form['news']

    cleaned = preprocess(news)

    vector = vectorizer.transform([cleaned])

    prediction = model.predict(vector)

    return render_template(
        "index.html",
        prediction=prediction[0]
    )


if __name__ == "__main__":

    app.run(debug=True)