from django.shortcuts import redirect
from django.urls import path

from main import views

urlpatterns = [
    path("", views.home, name="index"),
    # path("board", views.Board.as_view(), name="board"),
    path("discord", views.discord_redirect, name="discord"),
]
