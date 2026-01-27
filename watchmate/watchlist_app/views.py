from django.shortcuts import render
from django.views import View
from .models import Movie
from django.http import JsonResponse

# Create your views here.
def movie_list(request):
    movies = Movie.objects.all()
    data = {'movies': list(movies.values())}
    return JsonResponse(data)

def movie_details(request, pk):
    movie = Movie.objects.get(id=pk)
    data = {
        'title': movie.title,
        'description': movie.description,
        'active': movie.active
    }
    return JsonResponse(data)


class MovieView(View):
    def get(self, request, pk=None):
        if pk:
            movie = Movie.objects.get(id=pk)
            data = {
                'title': movie.title,
                'description': movie.description,
                'active': movie.active
            }
        else:
            movies = Movie.objects.all()
            data = {'movies': list(movies.values())}
        return JsonResponse(data)