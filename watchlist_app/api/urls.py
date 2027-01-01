from unittest.mock import patch

from django.urls import path, include
# from watchlist_app.api.views import movie_details, movie_list
from watchlist_app.api.views import ReviewDetail, ReviewList, StreamPlatformAV, StreamPlatformDetailAV, WatchListAV, WatchListDetailAV, ReviewCreate

# urlpatterns = [
#     path('list/', movie_list, name='movie_list'),
#     path('<int:pk>/', movie_details, name='movie_details')
# ]

urlpatterns = [
    path('watchlist/', WatchListAV.as_view(), name='watchlist-list'),
    path('watchlist/<int:pk>/', WatchListDetailAV.as_view(), name='watchlist-detail'),
    path('platforms/', StreamPlatformAV.as_view(), name='stream-list'),
    path('platforms/<int:pk>/', StreamPlatformDetailAV.as_view(), name='stream-detail'),
    path('watchlist/<int:pk>/review-create/', ReviewCreate.as_view(), name='review-create'),
    path('watchlist/<int:pk>/reviews/', ReviewList.as_view(), name='review-list'),
    path('watchlist/<int:watchlist_pk>/reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
]



