from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinominalNB

Questions = [
  "Hello",
  "Hi",
  "Good morning",
  "What is your name?",
  "How are you?",
  "Tell me about Python",
  "Explain Python",
  "Tell me about you",
  "Are you Jose Leal?"
]

Intentions = [
  "Greeting",
  "Greeting",
  "Greeting",
  "Name",
  "Name",
  "Python",
  "Python",
  "You",
  "You"
]

vectorizer = TfidVectorizer()
x = vectorizer.fit_transform(Questions)

Model = MultinominalNB()
Model.fit(x, Intentions)

def detect_intentions(text):
  text_vectorizer = vectorizer.transform([text])
  intention = Model.predict(text_vectorizer)[0]
  return intencion

