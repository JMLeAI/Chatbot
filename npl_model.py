from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

Questions = [
  "Hello",
  "Hi",
  "Good morning",
  "What is your name?",
  "How are you?",
  "How are you doing?",
  "How about you?"
  "Doing good?"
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
  "Feeling",
  "Feeling",
  "Feeling",
  "Feeling",
  "Python",
  "Python",
  "You",
  "You"
]

vectorizer = TfidfVectorizer()
x = vectorizer.fit_transform(Questions)

Model = MultinomialNB()
Model.fit(x, Intentions)

def detect_intentions(text):
  text_vectorizer = vectorizer.transform([text])
  Intentions = Model.predict(text_vectorizer)[0]
  return Intentions

