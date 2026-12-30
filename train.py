import pandas as pd
import joblib

from surprise import Dataset
from surprise import Reader
from surprise import SVD


print("Loading ratings...")

ratings = pd.read_csv(
    "data/ratings.csv"
)

# IMPORTANT because you have huge dataset
ratings = ratings.sample(
    n=300000,
    random_state=42
)

print("Preparing dataset...")

reader = Reader(
    rating_scale=(0.5,5)
)

data = Dataset.load_from_df(
    ratings[
        ["userId","movieId","rating"]
    ],
    reader
)

trainset = data.build_full_trainset()

print("Training model...")

model = SVD()

model.fit(trainset)

joblib.dump(
    model,
    "model.pkl"
)

print("DONE") 
