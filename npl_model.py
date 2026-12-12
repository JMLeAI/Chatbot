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

"""
Questions = [
  #Greeting
  "Hello",
  "Hi",
  "Good morning",
  "What is your name?",

  #Feeling
  "How are you?",
  "How are you doing?",
  "How about you?",
  "Doing good?",

  #Python
  "Tell me about Python",
  "Explain Python",

  #You
  "Tell me about you",
  "Are you Jose Leal?"
]

Intentions = [
  #Greeting
  "Greeting",
  "Greeting",
  "Greeting",
  "Name",

  #Feeling
  "Feeling",
  "Feeling",
  "Feeling",
  "Feeling",

  #Python
  "Python",
  "Python",

  #You
  "You",
  "You"
]
"""

vectorizer = TfidfVectorizer(
  lowercase=True,
  ngram_range=(1, 2)
)

x = vectorizer.fit_transform(Questions)

Model = MultinomialNB(alpha=0.1)
Model.fit(x, Intentions)

def detect_intentions(text):
  text_vectorizer = vectorizer.transform([text])

  if text_vectorizer.nnz == 0:
    return "Unknown"
    
  probabilities = Model.predict_proba(text_vectorizer)[0]

  max_probability = probabilities.max()
  
  if max_probability < 0.50:
    return "Unknown"

  return Model.predict(text_vectorizer)[0]

def get_answer(Intentions):

    if Intentions == "Unknown":
        return "I'm still learning! 🤖"

    answers = data[
        data["Intentions"] == Intentions
    ]["Answer"].dropna().tolist()

    if answers:
        return random.choice(answers)

    return "I don't have an answer yet."
