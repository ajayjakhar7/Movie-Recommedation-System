import streamlit as st
import requests


st.title(
    "Movie Recommendation System"
)

uid = st.number_input(
    "Enter User ID",
    min_value=1,
    value=1
)

if st.button(
    "Recommend"
):

    r = requests.get(
        f"http://127.0.0.1:8000/recommend/{uid}"
    )

    movies = r.json()

    st.subheader(
        "Recommended Movies"
    )

    for movie in movies:

        st.write(
            f"""
🎬 {movie['title']}

Genre: {movie['genre']}

Score: {movie['score']}
"""
        )