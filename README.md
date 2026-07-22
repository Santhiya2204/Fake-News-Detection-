# 📰 Fake News Detection using NLP

A Machine Learning-based Fake News Detection web application that classifies news articles as **FAKE** or **REAL** using Natural Language Processing (NLP). The project uses TF-IDF vectorization and a Passive Aggressive Classifier to analyze the text and predict its authenticity.

---

## 📌 Features

- Detects whether a news article is **FAKE** or **REAL**
- Text preprocessing using NLP techniques
- TF-IDF feature extraction
- Passive Aggressive Classifier for classification
- Simple Flask web interface
- Easy to train with a custom dataset

---

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Joblib
- HTML & CSS

---

## 📂 Project Structure

```
Fake-News-Detection/
│
├── app.py
├── train_model.py
├── fake_news.csv
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

---

## 📊 Dataset

This project uses a Fake News dataset containing the following columns:

| Column | Description |
|---------|-------------|
| title | News headline |
| text | News content |
| label | FAKE or REAL |

You can download a similar dataset from Kaggle.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/Fake-News-Detection.git
```

### 2. Navigate to the project folder

```bash
cd Fake-News-Detection
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Train the Model

Run:

```bash
python train_model.py
```

This will:

- Load the dataset
- Preprocess the text
- Train the model
- Save:
  - `model.pkl`
  - `vectorizer.pkl`

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

Paste a news article and click **Check News** to view the prediction.

---

## 🧠 NLP Techniques Used

- Text Cleaning
- Lowercasing
- Punctuation Removal
- Stopword Removal
- Stemming
- Tokenization
- TF-IDF Vectorization

---

## 🤖 Machine Learning Algorithm

**Passive Aggressive Classifier**

The Passive Aggressive Classifier is an online learning algorithm that performs well for large-scale text classification tasks. It updates the model only when a prediction is incorrect, making it efficient and suitable for fake news detection.

---

## 📈 Workflow

1. Load dataset
2. Clean and preprocess text
3. Convert text into numerical features using TF-IDF
4. Split data into training and testing sets
5. Train the Passive Aggressive Classifier
6. Save the trained model
7. Predict whether new news articles are FAKE or REAL

---

## 📸 Application Screenshot

Add a screenshot of the web application here.

Example:

```
screenshots/homepage.png
```

---

## 🔮 Future Improvements

- BERT-based fake news detection
- News source verification
- Confidence score for predictions
- News URL analysis
- Deep Learning models (LSTM, Bi-LSTM)
- Multilingual fake news detection
- News summarization before prediction
- REST API support

---

## 👩‍💻 Author

**Santhiya Sri R**

B.Tech Artificial Intelligence and Data Science

SNS College of Engineering

GitHub: https://github.com/santhiya2204

---

## 📜 License

This project is licensed under the MIT License.
