import pandas as pd
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

data = pd.read_excel(
  "LeAI_knowledge.xlsx",
  engine="openpyxl"
)

data.columns = data.columns.str.strip()
data = data.dropna(subset=["Question","Intention"])
Questions = data["Question"].astype(str).tolist()
Intentions = data["Intention"].astype(str).tolist()

vectorizer = TfidfVectorizer(
  lowercase=True,
  ngram_range=(1, 2)
)

x = vectorizer.fit_transform(Questions)

Model = MultinomialNB(alpha=0.1)
Model.fit(x, Intentions)

def detect_intentions(text):

  if not isinstance(text, str):
      return "Unknown"

  text = text.strip().lower()

  if not text:
      return "Unknown"
  
  text_vectorizer = vectorizer.transform([text])

  if text_vectorizer.nnz == 0:
    return "Unknown"
    
  probabilities = Model.predict_proba(text_vectorizer)[0]

  max_probability = probabilities.max()
  
  if max_probability < 0.50:
    return "Unknown"

  return Model.predict(text_vectorizer)[0]

def get_answer(intention, question):

    question = question.strip().lower()

    exact_match = data[
        data["Question"].astype(str).str.strip().str.lower() == question
    ]

    if not exact_match.empty:
        return exact_match.iloc[0]["Answer"]

    if intention == "Unknown":
        return "I'm still learning! Can you ask me differently?"

    answers = data[
        data["Intention"] == intention
    ]["Answer"].dropna().tolist()

    if answers:
        return random.choice(answers)

    return "I don't have an answer yet."
