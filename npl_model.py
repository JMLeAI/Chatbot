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

vectorizer = TfidfVectorizer(
  lowercase=True,
  ngram_range=(1, 2)
)

x = vectorizer.fit_transform(Questions)

Model = MultinomialNB()
Model.fit(x, Intentions)

def detect_intentions(text):
  text_vectorizer = vectorizer.transform([text])

  if text_vectorizer.nnz == 0:
    return "Unknown"
    
  probabilities = Model.predict_proba(text_vectorizer)[0]

  max_probability = probabilities.max()
  
  if max_probability < 0.50:
    return "Unknown"
  
  Intentions = Model.classes_[probabilities.argmax()]

  return Intentions

