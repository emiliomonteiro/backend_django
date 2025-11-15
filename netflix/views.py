import requests
from django.http import JsonResponse
from .models import Movie, Rating
from django.contrib.auth.decorators import login_required

from django.shortcuts import render

api = "bd8a882" 


LISTA_IMDB = [
    "tt0848228",  # The Avengers
    "tt0816692",  # Interstellar
    "tt0133093",  # The Matrix
    "tt1375666",  # Inception
    "tt4154796",  # Avengers: Endgame
    "tt2488496",  # Star Wars: The Force Awakens
    "tt4154756",  # Avengers: Infinity War
    "tt1877830",  # The Batman
    "tt0499549",  # Avatar
    "tt1630029",  # Avatar: The Way of Water
    "tt0468569",  # The Dark Knight
    "tt2975590",  # Batman v Superman: Dawn of Justice
    "tt3606756",  # Jungle Book
    "tt0381061",  # Casino Royale
    "tt0167260",  # The Lord of the Rings: The Return of the King
    "tt0120737",  # The Lord of the Rings: The Fellowship of the Ring
    "tt3749900",  # The Nice Guys
    "tt0107290",  # Jurassic Park
    "tt0110413",  # Léon: The Professional
]


def detalhes_filme(request, imdb_id):
    url = f"http://www.omdbapi.com/?apikey={api}&i={imdb_id}"
    response = requests.get(url).json()
    return render(request, "detalhes.html", {"filme": response})



@login_required
def home(request):
    for imdb_id in LISTA_IMDB:
        url = f"http://www.omdbapi.com/?apikey={api}&i={imdb_id}"
        response = requests.get(url).json()

        Movie.objects.get_or_create(
            imdb_id=imdb_id,
            defaults={
                "title": response.get("Title"),
                "year": response.get("Year"),
                "poster": response.get("Poster"),
            }
        )

    filmes = Movie.objects.all()
    return render(request, "home.html", {"filmes": filmes})
