import pandas as pd
import joblib


print("Loading model...")

model = joblib.load(
    "model.pkl"
)

movies = pd.read_csv(
    "data/movies.csv"
)

ratings = pd.read_csv(
    "data/ratings.csv"
)


def recommend(user_id):

    watched = set(
        ratings[
            ratings["userId"] == user_id
        ]["movieId"]
    )

    predictions = []

    count = 0

    for movie in movies["movieId"]:

        if movie not in watched:

            score = model.predict(
                user_id,
                movie
            ).est

            predictions.append(
                (movie, score)
            )

            count += 1

        # speed limit
        if count > 3000:
            break


    predictions.sort(
        key=lambda x: x[1],
        reverse=True
    )

    top = predictions[:10]

    results = []

    for movie_id, score in top:

        movie = movies[
            movies["movieId"] == movie_id
        ]

        title = movie[
            "title"
        ].values[0]

        genre = movie[
            "genres"
        ].values[0]

        results.append({
            "title": title,
            "genre": genre,
            "score": round(
                score,
                2
            )
        })

    return results 
