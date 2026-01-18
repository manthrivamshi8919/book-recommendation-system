import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("books.xls")
df = df[['title']].dropna().reset_index(drop=True)

# Convert text to vectors
vectorizer = TfidfVectorizer(stop_words="english")
vectors = vectorizer.fit_transform(df['title'])

# Create similarity matrix (this IS the recommendation engine)
similarity = cosine_similarity(vectors)

# Save files
pickle.dump(similarity, open("similarity.pkl", "wb"))
pickle.dump(df, open("data.pkl", "wb"))

print("✅ Recommendation engine trained & saved")
