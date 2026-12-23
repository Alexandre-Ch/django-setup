from django.urls import path

from .views import HomeView, post


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('post/', post, name='post'),
]
