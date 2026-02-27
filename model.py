import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

data = {
    "text": [
        "Win money now",
        "Claim your free prize",
        "Meeting tomorrow at 9am",
        "Let's have lunch",
        "You won a lottery"
    ],
    "label": ["spam", "spam", "not spam", "not spam", "spam"]
}

df = pd.DataFrame(data)

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["text"])
y = df["label"]

model = MultinomialNB()
model.fit(X, y)

def predict_spam(message):
    message_vector = vectorizer.transform([message])
    prediction = model.predict(message_vector)
    return prediction[0]