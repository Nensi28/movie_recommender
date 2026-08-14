"""
movie_recommender.py
----------------------
Loads movies.csv, converts each movie's genre + description into a
TF-IDF vector, then uses cosine similarity to find and recommend the
most similar movies to a given title.

Run generate_movies.py first to create the CSV this script needs.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- 1. Load the data ----------
df = pd.read_csv("movies.csv")
print(f"Loaded {len(df)} movies.\n")

# ---------- 2. Combine genre + description into one text field ----------
# We repeat the genre a couple times so it carries more weight in the
# similarity calculation than a single word would.
df["combined_text"] = (df["genre"] + " ") * 2 + df["description"]

# ---------- 3. Convert text into TF-IDF vectors ----------
# TF-IDF turns each movie's text into a row of numbers, where words that
# are frequent in ONE movie but rare across ALL movies get a higher score
# (they're more "distinctive" for that movie).
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["combined_text"])
print(f"TF-IDF matrix shape: {tfidf_matrix.shape}")
print("(rows = movies, columns = distinct words across all descriptions)\n")

# ---------- 4. Compute similarity between every pair of movies ----------
# cosine_similarity measures the angle between two vectors — closer to 1
# means the movies' text content is very similar, closer to 0 means unrelated.
similarity_matrix = cosine_similarity(tfidf_matrix)

# Build a lookup from movie title -> row index, so we can find any movie fast
title_to_index = pd.Series(df.index, index=df["title"])


# ---------- 5. The recommendation function ----------
def recommend(movie_title, top_n=5):
    if movie_title not in title_to_index:
        print(f"'{movie_title}' not found in the dataset.")
        return

    idx = title_to_index[movie_title]

    # Get similarity scores of this movie against every other movie
    scores = list(enumerate(similarity_matrix[idx]))

    # Sort by similarity score, highest first
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    # Skip index 0 because that's the movie itself (similarity = 1.0)
    top_matches = scores[1:top_n + 1]

    print(f"\nBecause you liked '{movie_title}' ({df.loc[idx, 'genre']}):")
    for i, (movie_idx, score) in enumerate(top_matches, start=1):
        title = df.loc[movie_idx, "title"]
        genre = df.loc[movie_idx, "genre"]
        print(f"  {i}. {title}  ({genre})  — similarity: {score:.3f}")


# ---------- 6. Try it out ----------
recommend("Starlight Odyssey", top_n=5)
recommend("Autumn Letters", top_n=5)
recommend("The Silent House", top_n=5)