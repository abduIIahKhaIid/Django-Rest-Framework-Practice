from django.urls import path, include
from .views import (WatchListAV, WatchListDetailAV, StreamPlatformAV, 
                    StreamPlatformDetailsAV, ReviewList, ReviewDetails,
                    ReviewCreate, StreamPlatformVS, UserReview )
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('stream', StreamPlatformVS, basename='streamplatform')

urlpatterns = [
    path("list/", WatchListAV.as_view(), name="watchlist_list"),
    path("<int:pk>/", WatchListDetailAV.as_view(), name="watchlist_details"),
    path("", include(router.urls)),
    # path("stream/", StreamPlatformAV.as_view(), name="streamplatform_list"),
    # path("stream/<int:pk>", StreamPlatformDetailsAV.as_view(), name="streamplatform_details"),
    
    # path("view/", MovieView.as_view(), name="movie_view"),
    # path("view/<int:pk>", MovieView.as_view(), name="movie_detail_view"),
    # path("review/", ReviewList.as_view(), name="review_list"),
    # path("review/<int:pk>", ReviewDetails.as_view(), name="review_details"),
    
    path("<int:pk>/review/", ReviewList.as_view(), name="review_list"),
    path("review/<int:pk>/", ReviewDetails.as_view(), name="review_details"),
    path("<int:pk>/review-create/", ReviewCreate.as_view(), name="review_create"),
    path("reviews/", UserReview.as_view(), name="user-review-details"),
]
