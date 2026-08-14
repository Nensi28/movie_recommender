# Movie Recommendation System

A content-based movie recommendation engine that suggests similar movies based
on genre and plot description, using TF-IDF and Cosine Similarity.

## What it does

Give it a movie title, and it recommends other movies with similar genre and
plot content — no user ratings needed, just the text describing each movie.

## How it works

1. **Load data** — a dataset of movies, each with a title, genre, and short
   description.
2. **Combine text** — merges genre + description into one text field per movie.
3. **Vectorize with TF-IDF** — converts each movie's text into a row of numbers,
   where distinctive words (rare across the dataset but frequent in one movie)
   get higher weight.
4. **Compute similarity** — uses Cosine Similarity to measure how close every
   pair of movies is in that vector space.
5. **Recommend** — for a given movie, returns the top-N most similar movies by
   similarity score.

## Tech stack

- Python
- Pandas — data handling
- Scikit-learn — TF-IDF vectorization and cosine similarity

## How to run it

```bash
# 1. Clone this repo
git clone https://github.com/nensikakadiya/movie-recommendation-system.git
cd movie-recommendation-system

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Generate the dataset
python generate_movies.py

# 5. Run the recommender
python movie_recommender.py
```

## Project files

| File | Purpose |
|---|---|
| `generate_movies.py` | Creates the movie dataset (`movies.csv`) |
| `movie_recommender.py` | Builds the TF-IDF model and generates recommendations |
| `requirements.txt` | Python libraries needed to run this project |

## Sample output

```
Because you liked 'Starlight Odyssey' (Sci-Fi):
  1. The Last Signal   (Sci-Fi)  — similarity: 0.383
  2. Neon Circuit       (Sci-Fi)  — similarity: 0.367
  3. Galactic Drift     (Sci-Fi)  — similarity: 0.363
  4. The Silent House   (Horror)  — similarity: 0.151
  5. Chasing Shadows    (Action)  — similarity: 0.000
```