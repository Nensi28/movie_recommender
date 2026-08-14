"""
generate_movies.py
--------------------
Creates a small dataset of fictional movies with a title, genre, and a
short plot description. We combine genre + description into one text
field so the model can learn "similarity" from both at once.

Run this first — it creates movies.csv
"""

import pandas as pd

movies = [
    {"title": "Starlight Odyssey", "genre": "Sci-Fi", "description": "A crew of explorers travels beyond the solar system to find a new home for humanity."},
    {"title": "Galactic Drift", "genre": "Sci-Fi", "description": "A lone pilot discovers an abandoned space station hiding a dangerous alien secret."},
    {"title": "Neon Circuit", "genre": "Sci-Fi", "description": "In a cyberpunk city, a hacker uncovers a conspiracy controlled by rogue artificial intelligence."},
    {"title": "The Last Signal", "genre": "Sci-Fi", "description": "Scientists race to decode a mysterious signal from deep space before it's too late."},
    {"title": "Chasing Shadows", "genre": "Action", "description": "An ex-soldier is pulled back into a world of espionage to stop a global threat."},
    {"title": "Firewall Protocol", "genre": "Action", "description": "A skilled agent must infiltrate a heavily guarded facility to steal classified data."},
    {"title": "Steel Horizon", "genre": "Action", "description": "A team of mercenaries takes on a dangerous mission in a war-torn city."},
    {"title": "Midnight Pursuit", "genre": "Action", "description": "A detective chases a notorious criminal through the streets of a sprawling metropolis."},
    {"title": "Laughing Out Loud", "genre": "Comedy", "description": "Two mismatched roommates cause chaos while trying to start a small business together."},
    {"title": "Wedding Chaos", "genre": "Comedy", "description": "A family reunion spirals into hilarious disaster during a chaotic wedding weekend."},
    {"title": "Office Shenanigans", "genre": "Comedy", "description": "A group of coworkers compete for a promotion using increasingly ridiculous schemes."},
    {"title": "Road Trip Rebels", "genre": "Comedy", "description": "Three childhood friends embark on a hilarious cross-country road trip full of mishaps."},
    {"title": "Autumn Letters", "genre": "Romance", "description": "Two strangers fall in love after exchanging letters over the course of a single autumn."},
    {"title": "Second Chances", "genre": "Romance", "description": "Former sweethearts reunite years later and must decide if their love is worth another try."},
    {"title": "Coffee Shop Hearts", "genre": "Romance", "description": "A barista and a regular customer slowly fall for each other over shared cups of coffee."},
    {"title": "Paris in Spring", "genre": "Romance", "description": "A young writer finds unexpected love while studying abroad in a beautiful European city."},
    {"title": "The Silent House", "genre": "Horror", "description": "A family moves into a new home and discovers it holds a terrifying, dark secret."},
    {"title": "Whispers in the Fog", "genre": "Horror", "description": "A group of friends get lost in the woods and are hunted by something unseen."},
    {"title": "The Haunting Hour", "genre": "Horror", "description": "A paranormal investigator explores an abandoned asylum with a horrifying history."},
    {"title": "Cursed Reflections", "genre": "Horror", "description": "A mysterious mirror begins showing visions that put its owner's life in danger."},
    {"title": "Broken Promises", "genre": "Drama", "description": "A family struggles to stay together after a devastating loss changes everything."},
    {"title": "The Long Road Home", "genre": "Drama", "description": "A soldier returns from war and must rebuild his relationship with his estranged family."},
    {"title": "Silent Ambitions", "genre": "Drama", "description": "A young musician sacrifices everything to chase a dream that slowly consumes her life."},
    {"title": "Fractured Bonds", "genre": "Drama", "description": "Two siblings confront old wounds while caring for their ailing father."},
]

df = pd.DataFrame(movies)
df.to_csv("movies.csv", index=False)
print(f"Dataset created: movies.csv ({len(df)} movies)")
print(df.head())