from django.shortcuts import render

# Create your views here.

from watchlist_app.models import Movie
from django.http import JsonResponse


def movie_list(request):
    movies = Movie.objects.all()
    # print(movies.values())
    
    data = {"movies": list(movies.values())}
    return JsonResponse(data)
