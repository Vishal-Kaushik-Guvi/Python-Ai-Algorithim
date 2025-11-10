# Step 1: Import libraries
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Step 2: Sample data (small & simple)
news = [
    "Government passes new education bill",
    "Aliens found on Mars say scientists",
    "New smartphone model launched in India",
    "Click here to win a free car now!",
    "Prime Minister inaugurates new hospital",
    "You won $1 million lottery, claim now!"
]

labels = ['REAL', 'FAKE', 'REAL', 'FAKE', 'REAL', 'FAKE']

# Step 3: Convert text into numerical data
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(news)

# Step 4: Train model
model = MultinomialNB()
model.fit(X, labels)

# Step 5: Test on new news
test_news = ["Government announces new health policy"]
test_vector = vectorizer.transform(test_news)
prediction = model.predict(test_vector)

print("News Headline:", test_news[0])
print("Prediction:", prediction[0])
