from django.urls import path
from Event.views import *

urlpatterns = [
    path("", HomeView.as_view(), name="event_home"),
    path("<slug:slug>", EventView.as_view(), name="event"),
]
