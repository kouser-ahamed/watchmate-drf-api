from django.urls import path, include
# from watchlist_app.api.views import movie_details, movie_list
from watchlist_app.api.views import WatchListAV, WatchListDetailAV

# urlpatterns = [
#     path('list/', movie_list, name='movie_list'),
#     path('<int:pk>/', movie_details, name='movie_details')
# ]

urlpatterns = [
    path('list/', WatchListAV.as_view(), name='movie_list'),
    path('<int:pk>/', WatchListDetailAV.as_view(), name='movie_details')
]



