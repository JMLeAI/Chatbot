from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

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

vectorizer = TfidfVectorizer()
x = vectorizer.fit_transform(Questions)

Model = MultinomialNB()
Model.fit(x, Intentions)

def detect_intentions(text):
  text_vectorizer = vectorizer.transform([text])
  Intentions = Model.predict(text_vectorizer)[0]
  return Intentions

