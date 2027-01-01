from unittest.mock import patch

from django.urls import path, include
# from watchlist_app.api.views import movie_details, movie_list
from watchlist_app.api.views import ReviewDetail, ReviewList, StreamPlatformAV, StreamPlatformDetailAV, WatchListAV, WatchListDetailAV, ReviewCreate

# urlpatterns = [
#     path('list/', movie_list, name='movie_list'),
#     path('<int:pk>/', movie_details, name='movie_details')
# ]

urlpatterns = [
    path('list/', WatchListAV.as_view(), name='watchlist_list'),
    path('list/<int:pk>/', WatchListDetailAV.as_view(), name='watchlist_details'),
    path('stream-platforms/', StreamPlatformAV.as_view(), name='stream_platforms'),
    path('stream-platforms/<int:pk>/', StreamPlatformDetailAV.as_view(), name='stream_platform_details'),
    
    
    
    path('list/<int:pk>/reviews-create/', ReviewCreate.as_view(), name='review-create'),
    path('list/<int:pk>/reviews/', ReviewList.as_view(), name='reviews-list'),
    path('list/<int:watchlist_pk>/reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),

]



