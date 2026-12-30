from fastapi import FastAPI
from recommend import recommend

app = FastAPI()


@app.get("/")
def home():

    return {
        "message":
        "Movie Recommendation API"
    }


@app.get("/recommend/{user}")

def get_movies(
    user:int
):

    return recommend(
        user
    )