from django.urls import path
from Project.views import *

urlpatterns = [
    path("", HomeView.as_view(), name="project_home"),
    path("<slug:slug>", PostView.as_view(), name="project_post"),
    path("category/<slug:slug>", CategoryView.as_view(), name="project_category"),
]
