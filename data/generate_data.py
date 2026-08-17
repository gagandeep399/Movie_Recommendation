"""
generate_data.py
-----------------
Generates a large synthetic movie dataset (10,000 rows) used to power the
content-based recommendation engine in this project.

The dataset is generated programmatically (not scraped) so the project
runs fully offline with zero external API keys / downloads required.
Every column mimics real-world movie metadata: title, genres, director,
cast, year, language, runtime, rating and a short plot description.

Run:
    python data/generate_data.py
Output:
    data/movies_dataset.csv  (10,000 rows)
"""

import random
import csv
import os

random.seed(42)

# ---------------------------------------------------------------------
# Building blocks used to construct realistic-looking movie metadata
# ---------------------------------------------------------------------

GENRES = [
    "Action", "Adventure", "Comedy", "Crime", "Drama", "Fantasy",
    "Horror", "Mystery", "Romance", "Sci-Fi", "Thriller", "War",
    "Animation", "Family", "Musical", "Biography", "History", "Sport"
]

ADJECTIVES = [
    "Silent", "Broken", "Golden", "Last", "Hidden", "Eternal", "Lost",
    "Crimson", "Midnight", "Forgotten", "Distant", "Burning", "Frozen",
    "Wild", "Sacred", "Rising", "Falling", "Dark", "Endless", "Secret"
]

NOUNS = [
    "Horizon", "Shadow", "Kingdom", "Legacy", "Journey", "Echo",
    "Storm", "River", "City", "Empire", "Dream", "Warrior", "Star",
    "Heart", "Truth", "Promise", "Memory", "Road", "Sky", "Flame"
]

CONNECTORS = ["of the", "of", "and the", "in the", "beyond the"]

PLACES = [
    "North", "Valley", "Ocean", "Mountain", "Desert", "City", "Forest",
    "Island", "Border", "Coast", "Frontier", "Wasteland"
]

FIRST_NAMES = [
    "Aarav", "Ravi", "Sarah", "John", "Mei", "Carlos", "Elena", "Omar",
    "Priya", "James", "Nina", "Diego", "Sofia", "Karan", "Anna", "Leo",
    "Zara", "Mark", "Aisha", "Tom"
]

LAST_NAMES = [
    "Sharma", "Smith", "Chen", "Garcia", "Khan", "Johnson", "Rossi",
    "Kapoor", "Müller", "Silva", "Nakamura", "Petrov", "Brown", "Lee",
    "Ahmed", "Fischer", "Costa", "Verma", "Novak", "Reddy"
]

LANGUAGES = ["English", "Hindi", "Spanish", "French", "Korean", "Japanese", "German"]

PLOT_TEMPLATES = [
    "A {adj} {noun} forces a group of strangers to confront their past.",
    "When {char} discovers a {adj} secret, everything they trust unravels.",
    "In a world torn apart by war, {char} sets out on a {adj} journey home.",
    "A detective races against time to solve a {adj} mystery in the {place}.",
    "Two rivals must join forces after a {adj} {noun} threatens their city.",
    "A young dreamer leaves the {place} to chase a {adj} {noun}.",
    "An unlikely friendship blooms during a {adj} summer in the {place}.",
    "A family's {adj} history resurfaces, changing everything they believed.",
    "After a tragic loss, {char} rediscovers hope on a {adj} adventure.",
    "A scientist's {adj} experiment spirals out of control, endangering the {place}.",
]


def make_title():
    pattern = random.choice([1, 1, 2, 2, 3])
    if pattern == 1:
        return f"The {random.choice(ADJECTIVES)} {random.choice(NOUNS)}"
    elif pattern == 2:
        return f"{random.choice(NOUNS)} {random.choice(CONNECTORS)} {random.choice(NOUNS)}"
    else:
        return f"{random.choice(ADJECTIVES)} {random.choice(PLACES)}"


def make_name():
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def make_plot():
    template = random.choice(PLOT_TEMPLATES)
    return template.format(
        adj=random.choice(ADJECTIVES).lower(),
        noun=random.choice(NOUNS).lower(),
        char=make_name().split()[0],
        place=random.choice(PLACES).lower(),
    )


def make_genres():
    k = random.choice([1, 1, 2, 2, 3])
    return "|".join(random.sample(GENRES, k))


def generate_dataset(n=10000):
    rows = []
    seen_titles = set()
    movie_id = 1
    while len(rows) < n:
        title = make_title()
        # allow duplicate-looking titles but keep unique key with year
        year = random.randint(1980, 2026)
        key = (title, year)
        if key in seen_titles:
            continue
        seen_titles.add(key)

        genres = make_genres()
        director = make_name()
        cast = ", ".join(make_name() for _ in range(3))
        language = random.choice(LANGUAGES)
        runtime = random.randint(80, 180)
        rating = round(random.uniform(3.0, 9.5), 1)
        votes = random.randint(50, 500000)
        plot = make_plot()

        rows.append([
            movie_id, title, year, genres, director, cast,
            language, runtime, rating, votes, plot
        ])
        movie_id += 1

    return rows


def main():
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "movies_dataset.csv")

    rows = generate_dataset(10000)

    header = [
        "movie_id", "title", "year", "genres", "director", "cast",
        "language", "runtime_minutes", "rating", "votes", "description"
    ]

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    print(f"Generated {len(rows)} movies -> {out_path}")


if __name__ == "__main__":
    main()
