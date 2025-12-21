from .models import Movie, Room
from django_filters import FilterSet

class MovieFilter(FilterSet):
    class Meta:
        model = Movie
        fields = {
            'country': ['exact'],
            'year': ['gt', 'lt'],
            'genre': ['exact'],
            'actor': ['exact'],
            'director': ['exact']


        }