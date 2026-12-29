from django.urls import path

from .views import HomeView, http_call_async, post


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('post/', post, name='post'),
    path('async/', http_call_async, name='async'),
]
